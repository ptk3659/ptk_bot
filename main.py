import discord
import os
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.all()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"✅ Logged in as {client.user}")

@client.event
async def on_voice_state_update(member, before, after):
    if before.channel != after.channel:
        log_channel = discord.utils.get(member.guild.text_channels, name="voice-log")
        if log_channel:
            # ✅ UTC 시간에 9시간 더해 한국 시간으로 변환
            now = (datetime.utcnow() + timedelta(hours=9)).strftime("%Y-%m-%d %H:%M:%S")

            if after.channel and not before.channel:
                msg = f"[{now}] 🔊 {member.display_name} entered `{after.channel.name}`"
            elif before.channel and not after.channel:
                msg = f"[{now}] 🔇 {member.display_name} left `{before.channel.name}`"
            else:
                msg = f"[{now}] 🔁 {member.display_name} moved from `{before.channel.name}` to `{after.channel.name}`"
            await log_channel.send(msg)

client.run(os.environ["DISCORD_TOKEN"])
