import aiohttp

from core.settings import Settings
from core.utils import ari_post, get_target_endpoint, logger


async def originate_call(target_number: str, audio_file_name: str) -> None:
    """
    Originate a call via ARI without blocking for events.
    """
    endpoint = get_target_endpoint(dialed_number=target_number)
    logger.info(f"Originating call to {endpoint} with CallerID {Settings.CALLER_ID}")

    await ari_post(
        "/channels",
        {
            "endpoint": endpoint,
            "extension": "s",
            "context": "default",
            "priority": 1,
            "callerId": Settings.CALLER_ID,
            "app": Settings.ARI_APP,
            "appArgs": audio_file_name,
        },
    )
    logger.info("Originate request sent.")


async def play_audio(session: aiohttp.ClientSession, channel_id: str, audio_file_name: str) -> None:
    """Play audio to a given channel."""
    logger.info(f"Playing audio '{audio_file_name}' to channel {channel_id}")
    await ari_post(f"/channels/{channel_id}/play", {"media": audio_file_name})
