import io
import os
import pygame
from PIL import Image,UnidentifiedImageError
def get_frames(image):
    frames=[]
    with Image.open(image)as file:
        try:
            while True:
                frame=file.copy()
                png_frame=io.BytesIO()
                frame.save(png_frame,"PNG")
                png_frame.seek(0)
                frames.append(pygame.image.load(png_frame))
                file.seek(file.tell()+1)
        except EOFError:...
    return frames        

print(get_frames("img/Missile/Sulphuric_Blast.webp"))