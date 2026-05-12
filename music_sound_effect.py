import pygame
pygame.mixer.init()
sound_effect= {

    "click": pygame.mixer.Sound("Music/CLICK.ogg"),
    "dragon": pygame.mixer.Sound("Music/lose_sfx.mp3")

}

# background music stays separate using play_music()
current_music = ""

def bg_music(file):
    global current_music
    if current_music != file:
        pygame.mixer.music.load(file)
        pygame.mixer.music.play(-1)
        current_music = file

def sounds_effect(name):
    sound_effect[name].play()