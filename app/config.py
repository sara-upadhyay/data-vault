import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "Data Vault")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"