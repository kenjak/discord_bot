# -*- coding: utf-8 -*-
import os
import json
import random
from dotenv import load_dotenv
import discord
from discord.ext import commands
import nest_asyncio

nest_asyncio.apply()
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

MOVIE_FILE = "movies.json"

# --- Helpers for loading/saving movies ---
def load_movies():
    if os.path.exists(MOVIE_FILE):
        with open(MOVIE_FILE, "r") as f:
            return json.load(f)
    return []

def save_movies(movies):
    with open(MOVIE_FILE, "w") as f:
        json.dump(movies, f, indent=4)

# Load existing movies at startup
movie_list = load_movies()

# --- Bot Events & Commands ---
@bot.event
async def on_ready():
    print(f"{bot.user} is online!")

@bot.command()
async def suggest(ctx, *, movie: str):
    movie_list.append(movie)
    save_movies(movie_list)
    await ctx.send(f"✅ '{movie}' has been added to the movie list!")

@bot.command()
async def randommovie(ctx):
    if movie_list:
        movie = random.choice(movie_list)
        await ctx.send(f"🎬 How about watching: **{movie}**")
    else:
        await ctx.send("❌ No movies have been suggested yet!")

@bot.command()
async def movielist(ctx):
    if movie_list:
        movies = "\n".join(f"- {m}" for m in movie_list)
        await ctx.send(f"📽️ Current movie suggestions:\n{movies}")
    else:
        await ctx.send("The movie list is empty.")

# Optional: remove a movie
@bot.command()
async def removemovie(ctx, *, movie: str):
    if movie in movie_list:
        movie_list.remove(movie)
        save_movies(movie_list)
        await ctx.send(f"🗑️ Removed '{movie}' from the list.")
    else:
        await ctx.send(f"❌ '{movie}' not found in the list.")

bot.run(TOKEN)
