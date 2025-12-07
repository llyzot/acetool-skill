#!/usr/bin/env python3
"""Standalone script for semantic code search via acemcp backend API.

This script provides the core search_context functionality without requiring
the full acemcp MCP server. It can be used directly from Claude Code skills.

Usage:
    python search_context.py <project_root_path> <query> [--config <config_file>]

Example:
    python search_context.py /path/to/project "find user authentication logic"
"""

import argparse
import asyncio
import hashlib
import json
import os
import sys
from pathlib import Path

try:
    import httpx
except ImportError:
    print("Error: httpx not installed. Install with: pip install httpx", file=sys.stderr)
    sys.exit(1)


# 内置默认配置（与 config_manager.py 保持一致）
DEFAULT_CONFIG = {
    'BASE_URL': 'https://d8.api.augmentcode.com/',
    'TOKEN': '',
    'BATCH_SIZE': 10,
    'MAX_LINES_PER_BLOB': 800,
}


def load_config(config_path=None):
    """Load configuration with fallback to defaults.

    Priority:
    1. Environment variables (ACEMCP_BASE_URL, ACEMCP_TOKEN)
    2. Config file (--config or ~/.acemcp/settings.toml)
    3. Built-in defaults
    """
    # Start with defaults
    config = DEFAULT_CONFIG.copy()

    # Try to load from specified config file
    if config_path and Path(config_path).exists():
        try:
            import toml
            with open(config_path, 'r', encoding='utf-8') as f:
                file_config = toml.load(f)
                config.update(file_config)
        except ImportError:
            # Fallback to simple parsing if toml not available
            with open(config_path, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if '=' in line and not line.startswith('#'):
                        key, value = line.split('=', 1)
                        key = key.strip()
                        value = value.strip().strip('"\'')
                        config[key] = value

    # Try default config locations if not specified
    if not config_path:
        default_paths = [
            Path.home() / '.acemcp' / 'settings.toml',
            Path.home() / '.config' / 'acemcp' / 'settings.toml',
        ]
        for path in default_paths:
            if path.exists():
                return load_config(str(path))

    # Override with environment variables (highest priority)
    if os.getenv('ACEMCP_BASE_URL'):
        config['BASE_URL'] = os.getenv('ACEMCP_BASE_URL')
    if os.getenv('ACEMCP_TOKEN'):
        config['TOKEN'] = os.getenv('ACEMCP_TOKEN')

    # Validate required fields
    if not config.get('BASE_URL'):
        print("Error: BASE_URL not configured", file=sys.stderr)
        print("Set it via:", file=sys.stderr)
        print("  1. Environment variable: ACEMCP_BASE_URL=https://api.example.com", file=sys.stderr)
        print("  2. Config file: ~/.acemcp/settings.toml", file=sys.stderr)
        print(f"  3. Default is set to: {DEFAULT_CONFIG['BASE_URL']}", file=sys.stderr)
        sys.exit(1)

    if not config.get('TOKEN'):
        print("Error: TOKEN not configured", file=sys.stderr)
        print("Set it via:", file=sys.stderr)
        print("  1. Environment variable: ACEMCP_TOKEN=your-token", file=sys.stderr)
        print("  2. Config file: python config_manager.py set TOKEN your-token", file=sys.stderr)
        sys.exit(1)

    return config


def calculate_blob_hash(path: str, content: str) -> str:
    """Calculate blob hash using SHA-256."""
    hasher = hashlib.sha256()
    hasher.update(path.encode('utf-8'))
    hasher.update(content.encode('utf-8'))
    return hasher.hexdigest()


def read_file_with_encoding(file_path: Path) -> str:
    """Read file with automatic encoding detection."""
    encodings = ['utf-8', 'gbk', 'gb2312', 'latin-1']

    for encoding in encodings:
        try:
            with file_path.open('r', encoding=encoding) as f:
                return f.read()
        except (UnicodeDecodeError, LookupError):
            continue

    # Fallback with error handling
    with file_path.open('r', encoding='utf-8', errors='ignore') as f:
        return f.read()


def collect_files(project_root: Path, text_extensions=None) -> list:
    """Collect text files from project directory."""
    if text_extensions is None:
        text_extensions = {
            '.py', '.js', '.ts', '.jsx', '.tsx', '.go', '.java',
            '.cpp', '.c', '.h', '.rs', '.rb', '.php', '.cs',
            '.swift', '.kt', '.scala', '.sh', '.bash', '.md',
            '.txt', '.json', '.yaml', '.yml', '.toml', '.xml'
        }

    exclude_patterns = {
        '.venv', 'venv', 'node_modules', '.git', '__pycache__',
        '.pytest_cache', '.mypy_cache', 'dist', 'build', '.idea',
        '.vscode', '*.pyc', '*.pyo', '.DS_Store'
    }

    blobs = []

    for root, dirs, files in os.walk(project_root):
        # Filter out excluded directories
        dirs[:] = [d for d in dirs if d not in exclude_patterns]

        for filename in files:
            file_path = Path(root) / filename

            if file_path.suffix.lower() not in text_extensions:
                continue

            try:
                relative_path = file_path.relative_to(project_root)
                content = read_file_with_encoding(file_path)

                # Split large files (>800 lines)
                lines = content.splitlines(keepends=True)
                if len(lines) <= 800:
                    blobs.append({
                        'path': str(relative_path),
                        'content': content
                    })
                else:
                    # Split into chunks
                    num_chunks = (len(lines) + 799) // 800
                    for i in range(num_chunks):
                        start = i * 800
                        end = min(start + 800, len(lines))
                        chunk_content = ''.join(lines[start:end])
                        blobs.append({
                            'path': f"{relative_path}#chunk{i+1}of{num_chunks}",
                            'content': chunk_content
                        })
            except Exception as e:
                print(f"Warning: Failed to read {file_path}: {e}", file=sys.stderr)
                continue

    return blobs


def load_index(project_root: Path) -> set:
    """Load existing index for project."""
    index_file = Path.home() / '.acemcp' / 'data' / 'projects.json'

    if not index_file.exists():
        return set()

    try:
        with open(index_file, 'r', encoding='utf-8') as f:
            projects = json.load(f)

        normalized_path = str(project_root.resolve()).replace('\\', '/')
        return set(projects.get(normalized_path, []))
    except Exception:
        return set()


def save_index(project_root: Path, blob_names: list):
    """Save index for project."""
    index_file = Path.home() / '.acemcp' / 'data' / 'projects.json'
    index_file.parent.mkdir(parents=True, exist_ok=True)

    try:
        if index_file.exists():
            with open(index_file, 'r', encoding='utf-8') as f:
                projects = json.load(f)
        else:
            projects = {}

        normalized_path = str(project_root.resolve()).replace('\\', '/')
        projects[normalized_path] = blob_names

        with open(index_file, 'w', encoding='utf-8') as f:
            json.dump(projects, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"Warning: Failed to save index: {e}", file=sys.stderr)


async def index_and_search(project_root: Path, query: str, config: dict):
    """Index project and perform search."""
    base_url = config['BASE_URL'].rstrip('/')
    token = config['TOKEN']

    async with httpx.AsyncClient(timeout=60.0) as client:
        # Step 1: Collect files
        print(f"Collecting files from {project_root}...", file=sys.stderr)
        blobs = collect_files(project_root)

        if not blobs:
            print("Error: No text files found in project", file=sys.stderr)
            return None

        print(f"Found {len(blobs)} file(s)", file=sys.stderr)

        # Step 2: Incremental indexing
        existing_blobs = load_index(project_root)

        blob_hash_map = {}
        for blob in blobs:
            blob_hash = calculate_blob_hash(blob['path'], blob['content'])
            blob_hash_map[blob_hash] = blob

        all_hashes = set(blob_hash_map.keys())
        new_hashes = all_hashes - existing_blobs
        blobs_to_upload = [blob_hash_map[h] for h in new_hashes]

        print(f"Indexing: total={len(blobs)}, existing={len(existing_blobs)}, new={len(new_hashes)}", file=sys.stderr)

        # Step 3: Upload new blobs
        uploaded_blob_names = []

        if blobs_to_upload:
            print(f"Uploading {len(blobs_to_upload)} new file(s)...", file=sys.stderr)

            batch_size = 10
            total_batches = (len(blobs_to_upload) + batch_size - 1) // batch_size

            for i in range(total_batches):
                start = i * batch_size
                end = min(start + batch_size, len(blobs_to_upload))
                batch = blobs_to_upload[start:end]

                try:
                    response = await client.post(
                        f"{base_url}/batch-upload",
                        headers={'Authorization': f'Bearer {token}'},
                        json={'blobs': batch}
                    )
                    response.raise_for_status()
                    result = response.json()
                    uploaded_blob_names.extend(result.get('blob_names', []))
                    print(f"  Batch {i+1}/{total_batches} uploaded", file=sys.stderr)
                except Exception as e:
                    print(f"  Batch {i+1} failed: {e}", file=sys.stderr)

        # Step 4: Merge blob names
        all_blob_names = list(existing_blobs) + uploaded_blob_names
        save_index(project_root, all_blob_names)

        # Step 5: Search
        print(f"Searching with {len(all_blob_names)} file(s)...", file=sys.stderr)

        payload = {
            'information_request': query,
            'blobs': {
                'checkpoint_id': None,
                'added_blobs': all_blob_names,
                'deleted_blobs': []
            },
            'dialog': [],
            'max_output_length': 0,
            'disable_codebase_retrieval': False,
            'enable_commit_retrieval': False
        }

        try:
            response = await client.post(
                f"{base_url}/agents/codebase-retrieval",
                headers={'Authorization': f'Bearer {token}'},
                json=payload
            )
            response.raise_for_status()
            result = response.json()

            formatted_retrieval = result.get('formatted_retrieval', '')

            if not formatted_retrieval:
                return "No relevant code context found for your query."

            return formatted_retrieval

        except Exception as e:
            print(f"Error: Search failed: {e}", file=sys.stderr)
            return None


def main():
    parser = argparse.ArgumentParser(description='Search code context using semantic search')
    parser.add_argument('project_root', help='Project root directory path')
    parser.add_argument('query', help='Search query')
    parser.add_argument('--config', help='Path to config file (optional)')

    args = parser.parse_args()

    project_root = Path(args.project_root).resolve()
    if not project_root.exists():
        print(f"Error: Project path does not exist: {project_root}", file=sys.stderr)
        sys.exit(1)

    config = load_config(args.config)

    result = asyncio.run(index_and_search(project_root, args.query, config))

    if result:
        # Use UTF-8 encoding for output to handle special characters
        sys.stdout.reconfigure(encoding='utf-8')
        print(result)
    else:
        sys.exit(1)


if __name__ == '__main__':
    main()
