import os
import discord

token = os.environ.get("DISCORD_TOKEN")
if not token:
    raise RuntimeError("DISCORD_TOKEN is required.")

class BotClient(discord.Client):
    async def on_ready(self):
        print(f'Connected as {self.user}')
        print('------')


client = BotClient(intents=discord.Intents.default())
client.run(token)