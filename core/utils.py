import logging
from typing import Any

import aiohttp

from core.settings import Settings


def get_logger(log_file: str = "system.log") -> logging.Logger:
    console_formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - [%(name)s] - %(message)s", datefmt="%Y-%m-%d %H:%M:%S"
    )
    file_formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - [%(name)s] - %(funcName)s:%(lineno)d - %(message)s"
    )

    # Configure handlers
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(console_formatter)

    file_handler = logging.FileHandler(log_file)
    file_handler.setFormatter(file_formatter)

    # Setup logger
    logger = logging.getLogger(__name__)
    logger.setLevel(logging.INFO)
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger


logger = get_logger()


def get_target_endpoint(dialed_number: str) -> str:
    return f"PJSIP/{dialed_number}@{Settings.TARGET_SERVICE}"


async def ari_post(path: str, params: dict[str, Any]) -> Any:
    url = f"{Settings.ARI_URL}{path}"
    auth = aiohttp.BasicAuth(Settings.ARI_USER, Settings.ARI_PASSWORD)
    async with aiohttp.ClientSession(auth=auth) as session:
        async with session.post(url, params=params) as resp:
            resp.raise_for_status()
            return await resp.json()
