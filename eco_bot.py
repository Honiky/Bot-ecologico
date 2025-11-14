import discord
from discord.ext import commands
import random 
import os
import requests

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Ha iniciado sesión como {bot.user}')
  
@bot.command()
async def saludo(ctx):
    await ctx.send("Hola, soy ecobot! 🌿🤖")
#bot ecologico
@bot.command()
async def ecotip(ctx):
    tips = [
        "Apaga las luces cuando no las necesites.",
        "Recuerda apagar las luces cuando no las uses para ahorrar energía y cuidar el planeta. 🌍💡",
        "Recicla papel, plástico y vidrio para reducir residuos. ♻️🗑️",
        "Usa bolsas reutilizables en lugar de plásticas. 🛍️🌿",
        "Planta un árbol para ayudar al medio ambiente. 🌳🌱"]
    await ctx.send(random.choice(tips))

@bot.command()
async def tiempo_descomposicion(ctx):
    items = {
        "Papel": "2-6 semanas",
        "Cáscara de plátano": "3-4 semanas",
        "Colilla de cigarrillo": "1-5 años",
        "Lata de aluminio": "80-200 años",
        "Botella de plástico": "450 años",
        "Redes de pesca": "600 años",
        "Vidrio": "1 millón de años"
    }
    item = random.choice(list(items.keys()))
    tiempo = items[item]
    await ctx.send(f"El tiempo de descomposición aproximado de {item} es de {tiempo}.")

token = "--------------------------------------------"
bot.run(token)
