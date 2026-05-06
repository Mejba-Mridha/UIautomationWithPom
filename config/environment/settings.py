from config.environment.env_config import get_env_config

env_config = get_env_config()
BASE_URL = env_config.get("base_url")       # Retrieves base_url from env_config dictionary
USERNAME = env_config.get("username")       # SauceDemo public username
PASSWORD = env_config.get("password")       # SauceDemo public password
