#!/usr/bin/env python3
"""Index management script for acetool skill.

Provides commands to view, clear, and manage project indexes.

Usage:
    python index_manager.py list                    # List all indexed projects
    python index_manager.py info <project_path>     # Show index info for project
    python index_manager.py clear <project_path>    # Clear index for project
    python index_manager.py clear-all               # Clear all indexes
"""

import argparse
import json
import sys
from pathlib import Path


def get_index_path():
    """Get index storage path."""
    return Path.home() / '.acemcp' / 'data' / 'projects.json'


def load_index():
    """Load project index data."""
    index_path = get_index_path()

    if not index_path.exists():
        return {}

    try:
        with open(index_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading index: {e}", file=sys.stderr)
        return {}


def save_index(projects):
    """Save project index data."""
    index_path = get_index_path()
    index_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        with open(index_path, 'w', encoding='utf-8') as f:
            json.dump(projects, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Error saving index: {e}", file=sys.stderr)
        return False


def list_projects():
    """List all indexed projects."""
    projects = load_index()

    if not projects:
        print("No indexed projects found.")
        return

    print(f"Indexed projects ({len(projects)}):")
    print()

    for project_path, blob_names in projects.items():
        print(f"  {project_path}")
        print(f"    Files indexed: {len(blob_names)}")
        print()


def show_project_info(project_path):
    """Show detailed information for a project."""
    projects = load_index()

    # Normalize path
    normalized_path = str(Path(project_path).resolve()).replace('\\', '/')

    blob_names = projects.get(normalized_path)

    if not blob_names:
        print(f"Project not found in index: {normalized_path}")
        print("\nAvailable projects:")
        for path in projects.keys():
            print(f"  {path}")
        return

    print(f"Project: {normalized_path}")
    print(f"Files indexed: {len(blob_names)}")
    print(f"\nIndex location: {get_index_path()}")

    # Show sample blob names
    if len(blob_names) > 0:
        print(f"\nSample blob names (first 10):")
        for i, blob_name in enumerate(blob_names[:10], 1):
            # Show just the hash (first 16 chars)
            print(f"  {i}. {blob_name[:16]}...")


def clear_project(project_path):
    """Clear index for a specific project."""
    projects = load_index()

    # Normalize path
    normalized_path = str(Path(project_path).resolve()).replace('\\', '/')

    if normalized_path not in projects:
        print(f"Project not found in index: {normalized_path}")
        return False

    blob_count = len(projects[normalized_path])
    del projects[normalized_path]

    if save_index(projects):
        print(f"Cleared index for {normalized_path} ({blob_count} files)")
        return True

    return False


def clear_all():
    """Clear all project indexes."""
    projects = load_index()

    if not projects:
        print("No indexes to clear.")
        return

    project_count = len(projects)
    total_blobs = sum(len(blobs) for blobs in projects.values())

    response = input(f"Clear {project_count} project(s) with {total_blobs} total files? (y/N): ")
    if response.lower() != 'y':
        print("Aborted.")
        return

    if save_index({}):
        print(f"Cleared {project_count} project index(es)")


def main():
    parser = argparse.ArgumentParser(description='Manage project indexes')
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')

    # List command
    subparsers.add_parser('list', help='List all indexed projects')

    # Info command
    info_parser = subparsers.add_parser('info', help='Show project index info')
    info_parser.add_argument('project_path', help='Project root path')

    # Clear command
    clear_parser = subparsers.add_parser('clear', help='Clear project index')
    clear_parser.add_argument('project_path', help='Project root path')

    # Clear-all command
    subparsers.add_parser('clear-all', help='Clear all project indexes')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    if args.command == 'list':
        list_projects()
    elif args.command == 'info':
        show_project_info(args.project_path)
    elif args.command == 'clear':
        if not clear_project(args.project_path):
            sys.exit(1)
    elif args.command == 'clear-all':
        clear_all()


if __name__ == '__main__':
    main()
