import discord

# Variabel intents menyimpan hak itimewa bot
intents = discord.Intents.default()
# Menagktifkan hak istimewa message-reading
intents.message_content = True
# Membuat bot di variabel klien dan mentransfernta hak istimewa
client = discord.Client(intents=intents)

@client.event
async def on_redy():
    print(f'kita telah masuk sebagai {client.user}')

@client.event 
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('$halo'):
        await message.channel.send("Hi!")
    elif message.content.startswith('$bye'):
        await message.channel.send("/U0001f642")
    else:
        await message.channel.send(message.content)
client.run("Enter your token here")