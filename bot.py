import os
import discord
intents = discord.Intents.default()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Connecté en tant que {client.user}')

client.run(os.environnement["DISCORD_TOKEN"])






