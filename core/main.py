import asyncio

from core.call import originate_call
from core.event import event_listener


async def main() -> None:
    listener_task = asyncio.create_task(event_listener())

    target_number = "024xxxxxxx"
    audio_file_name = "sound:demo-congrats"

    await asyncio.sleep(2)
    await originate_call(target_number=target_number, audio_file_name=audio_file_name)

    await listener_task


if __name__ == "__main__":
    asyncio.run(main())
