# تحميل ملفات الصوت
import os
import pygame


def load_sound(filename):
    # بندور على الملف جنب الكود، مهما شغلته منين
    filename = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)
    if not os.path.exists(filename):
        print(f"Warning: '{filename}' not found in the folder!")
        return None
    sound = pygame.mixer.Sound(filename)
    sound.set_volume(1.0)
    return sound


def load_sounds():
    pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
    # (صوت السواقة، صوت الدريفت)
    return load_sound("drift_video.mp3"), load_sound("drift_sound.mp3")
