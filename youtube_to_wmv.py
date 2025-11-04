from pytubefix import YouTube
from moviepy.editor import VideoFileClip
import os

def download_youtube_video(url, output_folder="videos_wmv"):
    # Crear carpeta de salida si no existe
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    print(f"Descargando video desde: {url}")
    yt = YouTube(url)
    video_stream = yt.streams.get_highest_resolution()
    temp_path = video_stream.download(output_path=output_folder, filename="temp_video.mp4")

    # Ruta final en formato WMV
    final_path = os.path.join(output_folder, f"{yt.title}.wmv")

    print("Convirtiendo a formato WMV...")
    clip = VideoFileClip(temp_path)
    clip.write_videofile(final_path, codec='libx264')  # usa ffmpeg internamente
    clip.close()

    # Eliminar el archivo temporal MP4
    os.remove(temp_path)

    print(f" Video guardado en: {final_path}")
    return final_path


if __name__ == "__main__":
    url = input("Ingresa la URL del video de YouTube: ").strip()
    download_youtube_video(url)
