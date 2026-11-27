import os
import discord
from discord.ext import commands
from logic import process_image
from config import TOKEN

# Inisialisasi bot
intents = discord.Intents.default()
intents.message_content = True  # Diperlukan untuk mendapatkan konten pesan
bot = commands.Bot(command_prefix="!", intents=intents)

# Event saat bot siap
@bot.event
async def on_ready():
    print(f'Kami telah masuk sebagai {bot.user}')

# Perintah mulai
@bot.command(name='start')
async def start(ctx):
    await ctx.send("Halo! Kirimkan foto kepada saya, dan saya akan menyembunyikan wajah di dalamnya.")

# Handler gambar
@bot.event
async def on_message(message):
    # Memeriksa bahwa pesan bukan dari bot itu sendiri
    if message.author == bot.user:
        return
    
    # Memeriksa bahwa pesan berisi lampiran
    if message.attachments:
        try:
            attachment = message.attachments[0]
            # Memeriksa bahwa ini adalah gambar
            if attachment.filename.lower().endswith(('.png', '.jpg', '.jpeg')):
                # Menentukan ekstensi file
                file_ext = '.jpg' if attachment.filename.lower().endswith('.jpg') else '.png'
                
                # Menetapkan jalur untuk file input dan output
                input_file_path = f"input{file_ext}"
                output_file_path = f"output{file_ext}"
                
                # Menyimpan gambar input
                await attachment.save(input_file_path)

                # Memproses gambar (mengaburkan wajah)
                process_image(input_file_path, output_file_path)

                # Mengirim gambar yang telah diproses
                await message.channel.send(file=discord.File(output_file_path))

                # Menghapus file sementara
                os.remove(input_file_path)
                os.remove(output_file_path)
            else:
                await message.channel.send("Mohon kirimkan gambar dalam format PNG, JPG, atau JPEG.")
        
        except Exception as e:
            await message.channel.send(f"Terjadi kesalahan: {str(e)}")
    
    # Jangan lupa memproses perintah
    await bot.process_commands(message)

@bot.command(name='info')
async def help_command(ctx):
    await ctx.send("Kirimkan foto kepada saya, dan saya akan mengaburkan wajah di dalamnya.")

if __name__ == "__main__":
    bot.run(TOKEN)