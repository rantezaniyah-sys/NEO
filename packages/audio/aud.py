import pygame

class sound:
  def __init__(self, audio_file):
    self.audio_file = audio_file
    pygame.mixer.init()
    self.sound = pygame.mixer.Sound(audio_file)
    pass
  def play(self):
    self.sound.play()
    pass
  def stop(self):
    self.sound.stop()
    pass
  def set_volume(self, volume):
    self.sound.set_volume(volume)
    pass
  pass
