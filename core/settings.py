import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass
class Settings:
    ARI_URL: str = os.getenv("ARI_URL")
    ARI_WS_URL: str = os.getenv("ARI_WS_URL")
    ARI_USER: str = os.getenv("ARI_USER")
    ARI_PASSWORD: str = os.getenv("ARI_PASSWORD")
    ARI_APP: str = os.getenv("ARI_APP")
    TARGET_SERVICE: str = os.getenv("TARGET_SERVICE")
    CALLER_ID: str = os.getenv("CALLER_ID")
