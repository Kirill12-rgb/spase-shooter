from PIL import Image, ImageSequence
import os

def split_gif_to_frames(gif_path, output_folder):
    # Проверяем существование папки, и создаем ее, если она не существует
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # Открываем GIF-изображение
    gif = Image.open(gif_path)
    
    gif_info = {
        "filename": os.path.basename(gif_path),
        "size": gif.size,
        "mode": gif.mode,
        "duration": gif.info.get("duration", 0),
        "frames": sum(1 for _ in ImageSequence.Iterator(gif)),
    }

    # Извлекаем кадры из GIF-изображения
    frames = [frame.copy() for frame in ImageSequence.Iterator(gif)]

    # Сохраняем каждый кадр в отдельный файл
    for i, frame in enumerate(frames):
        frame.save(f"{output_folder}/frame_{i}.png", "PNG")
        
    # Сохраняем информацию в текстовый файл
    info_path = os.path.join(output_folder, "gif_info.txt")
    with open(info_path, "w", encoding="utf-8") as f:
        f.write(f"GIF File: {gif_info['filename']}\n")
        f.write(f"Size: {gif_info['size']}\n")
        f.write(f"Mode: {gif_info['mode']}\n")
        f.write(f"Duration per frame (ms): {gif_info['duration']}\n")
        f.write(f"Total frames: {gif_info['frames']}\n")
        



if __name__ == "__main__":
    split_gif_to_frames("transparent_circle_fixed.gif", "transparent_circle_fixed")

