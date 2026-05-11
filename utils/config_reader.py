import os
from dotenv import load_dotenv

load_dotenv()

def get_config():
    return {
        "BASE_URL": os.getenv("BASE_URL"),
        "USERNAME": os.getenv("APP_USERNAME"),
        "PASSWORD": os.getenv("APP_PASSWORD"),
        "BROWSER": os.getenv("BROWSER", "chromium"),
        "HEADLESS": os.getenv("HEADLESS", "false").lower() == "true"
    }
