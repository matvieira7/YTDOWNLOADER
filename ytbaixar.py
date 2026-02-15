import yt_dlp
import os
import sys

if getattr(sys, 'frozen', False):
    script_dir = os.path.dirname(sys.executable)
    ffmpeg_path = os.path.join(sys._MEIPASS, 'ffmpeg', 'bin', 'ffmpeg.exe')
else:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    ffmpeg_path = os.path.join(script_dir, 'ffmpeg', 'bin', 'ffmpeg.exe')

print("Digite a pasta onde deseja salvar os vídeos (ou Enter para padrão 'Downloads' na pasta do .exe'):")
user_path = input("> ").strip()

if user_path:
    download_folder = user_path
else:
    download_folder = os.path.join(script_dir, 'Downloads')

os.makedirs(download_folder, exist_ok=True)

def progress_hook(d):
    if d['status'] == 'downloading':
        total = d.get('total_bytes') or d.get('total_bytes_estimate')
        if total:
            percent = d['downloaded_bytes'] / total * 100
            print(f"Baixando: {percent:.2f}% concluído", end='\r')
    elif d['status'] == 'finished':
        print("\n✅ Download concluído!")

ydl_opts = {
    'format': 'bestvideo+bestaudio/best',
    'outtmpl': os.path.join(download_folder, '%(title)s.%(ext)s'),
    'progress_hooks': [progress_hook],
    'ffmpeg_location': ffmpeg_path
}

print("\n=== YT Baixar | Downloader de YouTube ===")
print("Digite o link do YouTube e pressione Enter.")
print("Digite 0 para sair.\n")
print(f"Os vídeos serão salvos em: {download_folder}\n")

while True:
    link = input("> ").strip()
    
    if link == "0":
        print("Saindo do programa... 👋")
        break
    
    if not link:
        print("⚠️ Nenhum link fornecido, tente novamente.")
        continue
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([link])
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        print("Tente outro link ou digite 0 para sair.\n")