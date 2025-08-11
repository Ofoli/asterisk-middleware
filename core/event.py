from typing import Any, Dict

import aiohttp

from core.call import play_audio
from core.settings import Settings
from core.utils import logger


async def _handle_event(event: Dict[str, Any], session: aiohttp.ClientSession) -> None:
    """Process ARI events and act accordingly."""

    event_type = event.get("type")
    channel = event.get("channel", {})
    channel_id = channel.get("id", "unknown")
    state = channel.get("state", "unknown")
    event_args = event.get("args", ["sound:default-audio"])

    if event_type == "StasisStart":
        logger.info(f"New channel entered Stasis: {channel_id} | State: {state}")
        if state == "Up":
            audio_file = event_args[0]
            await play_audio(session, channel_id, audio_file)

    elif event_type == "ChannelStateChange":
        logger.info(f"Channel {channel_id} state changed to {state}")
        if state == "Up":
            audio_file = event_args[0]
            await play_audio(session, channel_id, audio_file)

    elif event_type == "ChannelHangupRequest":
        logger.info(f"Channel {channel_id} is hanging up.")

    elif event_type == "StasisEnd":
        logger.info(f"Channel {channel_id} left Stasis.")


async def event_listener() -> None:
    """
    Connect to ARI WebSocket and listen for events indefinitely.
    """
    ws_url = f"{Settings.ARI_WS_URL}/events?api_key={Settings.ARI_USER}:{Settings.ARI_PASSWORD}&app={Settings.ARI_APP}"
    async with aiohttp.ClientSession() as session:
        async with session.ws_connect(ws_url) as ws:
            logger.info("Connected to ARI WebSocket. Listening for events...")
            async for msg in ws:
                if msg.type == aiohttp.WSMsgType.TEXT:
                    event = msg.json()
                    await _handle_event(event, session)
                elif msg.type == aiohttp.WSMsgType.ERROR:
                    logger.error(f"WebSocket error: {msg.data}")
                    break
