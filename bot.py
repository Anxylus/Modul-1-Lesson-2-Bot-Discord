import discord
from discord.ext import commands
from config import token
import os
import requests
import random


intents = discord.Intents.default()
intents.message_content = True

client = commands.Bot(command_prefix='/', intents=intents)

@client.event
async def on_ready():
    print(f'Kita telah login sebagai {client.user}')

@client.command()
async def about(ctx):
    await ctx.send('Ini adalah echo-bot yang dibuat dengan pustaka discord.py!')



# =========== Informasi Bot ===========



INFO = {
    "fitur1": "Berinteraksi dengan pengguna",
    "fitur2": "Bermain coin flip",
    "fitur3": "Menampilkan informasi bot",
}

@client.command()
async def pinfo(ctx):
    embed = discord.Embed(
        title="Informasi Bot",
        description="Berikut adalah beberapa informasi tentang bot ini:",
        color=discord.Color.green()
    )
    for key in INFO.keys():
        embed.add_field(name=key, value=INFO[key], inline=False)
    await ctx.send(embed=embed)



# =========== Guess The Number ===========



@client.command()
async def pguess(ctx):
    number = random.randint(1, 10)
    await ctx.send("🎲 Aku sudah memilih angka antara **1 dan 10**. Coba tebak!")

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    try:
        msg = await client.wait_for("message", check=check, timeout=15.0)
        guess = int(msg.content)
        if guess == number:
            responses = [
                "🎉 Hebat! Kamu benar!",
                "🔥 Mantap! Angkanya itu!",
                "🧠 Kamu jenius, itu benar banget!",
            ]
            await ctx.send(random.choice(responses))
        else:
            await ctx.send(f"😅 Salah! Angka yang benar adalah **{number}**.")
    except ValueError:
        await ctx.send("⚠️ Masukkan angka yang valid ya (1–10)!")
    except TimeoutError:
        await ctx.send("⌛ Waktu habis! Kamu terlalu lama menebak.")



client.run(token)
