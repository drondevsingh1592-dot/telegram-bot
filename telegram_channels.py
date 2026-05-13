from telethon import TelegramClient
from telethon.tl.functions.channels import GetParticipantRequest
from telethon.tl.functions.messages import ExportChatInviteRequest
from telethon.tl.types import ChannelParticipantCreator


# Put your own values here
api_id = 33311179
api_hash = "35d0486a3b5ec789c3250549e0d1aeda"


client = TelegramClient("my_session", api_id, api_hash)


async def my_channels():

    dialogs = await client.get_dialogs()
    me = await client.get_me()

    print("\nYour channels:\n")

    for dialog in dialogs:

        if not dialog.is_channel:
            continue

        try:

            participant = await client(
                GetParticipantRequest(
                    dialog.entity,
                    me.id
                )
            )

            if isinstance(
                participant.participant,
                ChannelParticipantCreator
            ):

                name = dialog.name

                if dialog.entity.username:
                    link = f"https://t.me/{dialog.entity.username}"
                else:
                    invite = await client(
                        ExportChatInviteRequest(
                            dialog.entity
                        )
                    )
                    link = invite.link

                print(name)
                print(link)

        except Exception:
            pass


with client:
    client.loop.run_until_complete(
        my_channels()
    )