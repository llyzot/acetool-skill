#!/usr/bin/env python3
"""Configuration management script for acetool skill.

Provides commands to view, edit, and validate acemcp configuration.

Usage:
    python config_manager.py show              # Show current config
    python config_manager.py set KEY VALUE     # Set config value
    python config_manager.py validate          # Validate API token
    python config_manager.py init              # Initialize default config
"""

import argparse
import os
import sys
from pathlib import Path


# 内置默认配置
DEFAULT_CONFIG = {
    'BASE_URL': 'xxxxxx/',
    'TOKEN': 'xxxxx',  # 用户需要设置
    'BATCH_SIZE': '10',
    'MAX_LINES_PER_BLOB': '800',
    'TEXT_EXTENSIONS': [
        '.py', '.js', '.ts', '.jsx', '.tsx', '.go', '.java',
        '.cpp', '.c', '.h', '.rs', '.rb', '.php', '.cs',
        '.swift', '.kt', '.scala', '.sh', '.bash', '.md',
        '.txt', '.json', '.yaml', '.yml', '.toml', '.xml'
    ],
    'EXCLUDE_PATTERNS': [
        '.venv', 'venv', 'node_modules', '.git', '__pycache__',
        'dist', 'build', '.idea', '.vscode', '*.pyc'
    ]
}


def get_config_path():
    """Get configuration file path."""
    config_path = Path.home() / '.acemcp' / 'settings.toml'
    return config_path


def load_config():
    """Load configuration with fallback to defaults.

    Priority:
    1. Environment variables (ACEMCP_BASE_URL, ACEMCP_TOKEN)
    2. Config file (~/.acemcp/settings.toml)
    3. Built-in defaults
    """
    # Start with defaults
    config = DEFAULT_CONFIG.copy()

    # Load from file if exists
    config_path = get_config_path()
    if config_path.exists():
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if '=' in line and not line.startswith('#'):
                        key, value = line.split('=', 1)
                        key = key.strip()
                        value = value.strip().strip('"\'')
                        # Handle list values
                        if value.startswith('[') and value.endswith(']'):
                            value = value[1:-1].split(',')
                            value = [v.strip().strip('"\'') for v in value]
                        config[key] = value
        except Exception as e:
            print(f"Warning: Error reading config file: {e}", file=sys.stderr)

    # Override with environment variables (highest priority)
    if os.getenv('ACEMCP_BASE_URL'):
        config['BASE_URL'] = os.getenv('ACEMCP_BASE_URL')
    if os.getenv('ACEMCP_TOKEN'):
        config['TOKEN'] = os.getenv('ACEMCP_TOKEN')

    return config


def save_config(config):
    """Save configuration to file."""
    config_path = get_config_path()
    config_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        with open(config_path, 'w', encoding='utf-8') as f:
            f.write("# Acemcp Configuration\n\n")

            for key, value in config.items():
                if isinstance(value, list):
                    formatted_value = '[' + ', '.join(f'"{v}"' for v in value) + ']'
                else:
                    formatted_value = f'"{value}"'
                f.write(f'{key} = {formatted_value}\n')

        print(f"Configuration saved to: {config_path}")
        return True
    except Exception as e:
        print(f"Error saving config: {e}", file=sys.stderr)
        return False


def show_config():
    """Display current configuration."""
    config = load_config()

    if not config:
        print("No configuration found. Run 'init' to create default config.")
        return

    config_path = get_config_path()
    print(f"Configuration file: {config_path}")
    print()

    for key, value in config.items():
        if key == 'TOKEN' and value:
            # Mask token for security
            masked = value[:8] + '...' + value[-4:] if len(value) > 12 else '***'
            print(f"{key:20} = {masked}")
        else:
            print(f"{key:20} = {value}")


def set_config(key, value):
    """Set a configuration value."""
    config = load_config()

    # Special handling for list values
    if key in ['TEXT_EXTENSIONS', 'EXCLUDE_PATTERNS']:
        if ',' in value:
            value = [v.strip() for v in value.split(',')]

    config[key] = value

    if save_config(config):
        print(f"Set {key} = {value}")


def init_config():
    """Initialize default configuration."""
    config_path = get_config_path()

    if config_path.exists():
        response = input(f"Config already exists at {config_path}. Overwrite? (y/N): ")
        if response.lower() != 'y':
            print("Aborted.")
            return

    # Use built-in defaults
    if save_config(DEFAULT_CONFIG):
        print("\nDefault configuration created.")
        print(f"Config file: {config_path}")
        print(f"\nCurrent BASE_URL: {DEFAULT_CONFIG['BASE_URL']}")
        if DEFAULT_CONFIG['TOKEN']:
            print(f"TOKEN is set (masked)")
        else:
            print("TOKEN is not set. Use 'set TOKEN your-token' to configure.")


def validate_token():
    """Validate API token by making a test request."""
    config = load_config()

    base_url = config.get('BASE_URL', '')
    token = config.get('TOKEN', '')

    if not base_url or not token:
        print("Error: BASE_URL and TOKEN must be configured", file=sys.stderr)
        return False

    if base_url == 'https://your-api-endpoint.com' or token == 'your-token-here':
        print("Error: Please configure BASE_URL and TOKEN with actual values", file=sys.stderr)
        return False

    try:
        import httpx
        import asyncio

        async def test_api():
            async with httpx.AsyncClient(timeout=10.0) as client:
                # Try a simple API call
                response = await client.get(
                    f"{base_url.rstrip('/')}/health",
                    headers={'Authorization': f'Bearer {token}'}
                )
                return response.status_code

        status_code = asyncio.run(test_api())

        if status_code == 200:
            print("[OK] Token is valid and API is accessible")
            return True
        elif status_code == 401:
            print("[ERROR] Token is invalid (401 Unauthorized)", file=sys.stderr)
            return False
        elif status_code == 403:
            print("[ERROR] Token does not have permission (403 Forbidden)", file=sys.stderr)
            return False
        else:
            print(f"[ERROR] API returned status code: {status_code}", file=sys.stderr)
            return False

    except ImportError:
        print("Error: httpx not installed. Install with: pip install httpx", file=sys.stderr)
        return False
    except Exception as e:
        print(f"Error validating token: {e}", file=sys.stderr)
        return False


def main():
    parser = argparse.ArgumentParser(description='Manage acetool configuration')
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')

    # Show command
    subparsers.add_parser('show', help='Show current configuration')

    # Set command
    set_parser = subparsers.add_parser('set', help='Set configuration value')
    set_parser.add_argument('key', help='Configuration key')
    set_parser.add_argument('value', help='Configuration value')

    # Validate command
    subparsers.add_parser('validate', help='Validate API token')

    # Init command
    subparsers.add_parser('init', help='Initialize default configuration')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    if args.command == 'show':
        show_config()
    elif args.command == 'set':
        set_config(args.key, args.value)
    elif args.command == 'validate':
        if not validate_token():
            sys.exit(1)
    elif args.command == 'init':
        init_config()


if __name__ == '__main__':
    main()
