import yaml
import os

def load_config_by_path(path: str) -> dict:
    """
    Load a configuration file from the specified path.

    Args:
        path (str): The path to the configuration file.

    Returns:
        dict: The loaded configuration as a dictionary.
    """

    if not os.path.exists(path):
        raise FileNotFoundError(f"The configuration file at {path} does not exist.")

    with open(path, 'r') as file:
        config = yaml.load(file, Loader=yaml.FullLoader)

    return config