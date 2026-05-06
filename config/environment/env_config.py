from pathlib import Path
import yaml
from dotenv import load_dotenv
import os


def get_env_config():
    load_dotenv()  # Loads variables from the .env file into Python's environment.
    env = os.getenv("ENV", "rc")  # Reads the environment variable ENV. If not found, defaults to "rc".

    config_path = Path(__file__).resolve().parent / f"{env}.yaml"
    with open(config_path, "r") as file:
        return yaml.safe_load(file)
