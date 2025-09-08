import pygame
import os
import random
import config

class SoundHandler():
    def __init__(self):
        pygame.mixer.init()
        self.wheel_rolling = "sounds/WheelsRolling.wav"
        self.volume = config.SOUND_VOLUME
        

    def playLand(self):
        """Play a random land sound from the sounds folder."""
        land_sounds = ["Land_1.wav", "Land_2.wav", "Land_3.wav", "Land_4.wav", "Land_5.wav"]
        sound_file = os.path.join("sounds", random.choice(land_sounds))
        sound = pygame.mixer.Sound(sound_file)
        sound.set_volume(self.volume)
        sound.play()

    def playPop(self):
        """Play a random land sound from the sounds folder."""
        pop_sounds = ["Pop_1.wav", "Pop_2.wav", "Pop_3.wav", "Pop_4.wav", "Pop_5.wav", "Pop_6.wav"]
        sound_file = os.path.join("sounds", random.choice(pop_sounds))
        sound = pygame.mixer.Sound(sound_file)
        sound.set_volume(self.volume)
        sound.play()

    def playWheelRolling(self):
        """Play the wheel rolling sound in a loop until stopped."""
        sound = pygame.mixer.Sound(self.wheel_rolling)
        sound.set_volume(self.volume)
        self.wheel_channel = sound.play(loops=-1)

    def stopWheelRolling(self):
        """Stop the wheel rolling sound."""
        if self.wheel_channel:
            self.wheel_channel.stop()