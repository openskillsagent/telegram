"""
Environment variable loader.
Loads PRIVATE_BOT_TOKEN and PRIVATE_BOT_NAME from .env file.
"""


def load_env_var(env_file_path: str, var_name: str) -> str:
    """
    Load an environment variable from .env file.

    Args:
        env_file_path: Path to .env file
        var_name: Name of the variable to load

    Returns:
        The variable value as string

    Raises:
        FileNotFoundError: If .env file doesn't exist
        ValueError: If variable is not found in .env file
    """
    try:
        with open(env_file_path, 'r') as f:
            for line in f:
                line = line.strip()
                if line.startswith(f'{var_name}='):
                    value = line.split('=', 1)[1].strip()
                    if value:
                        return value
    except FileNotFoundError:
        raise FileNotFoundError(f"Environment file not found: {env_file_path}")

    raise ValueError(f"{var_name} not found in environment file")


def load_bot_token(env_file_path: str) -> str:
    """
    Load PRIVATE_BOT_TOKEN from .env file.

    Args:
        env_file_path: Path to .env file

    Returns:
        The bot token string

    Raises:
        FileNotFoundError: If .env file doesn't exist
        ValueError: If PRIVATE_BOT_TOKEN is not found in .env file
    """
    return load_env_var(env_file_path, 'PRIVATE_BOT_TOKEN')


def load_bot_name(env_file_path: str) -> str:
    """
    Load PRIVATE_BOT_NAME from .env file.

    Args:
        env_file_path: Path to .env file

    Returns:
        The bot name string

    Raises:
        FileNotFoundError: If .env file doesn't exist
        ValueError: If PRIVATE_BOT_NAME is not found in .env file
    """
    return load_env_var(env_file_path, 'PRIVATE_BOT_NAME')
