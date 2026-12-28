import pygame

class window:
  def __init__(self, color=(0, 0, 0), width=1280, height=720, title="NEO Graphics"):
    pygame.init()
    self.width = width
    self.height = height
    self.title = title
    self.window = pygame.display.set_mode((self.width, self.height))
    pygame.display.set_caption(self.title)
    self.running = True
    self.clear(color)
    self.render()
    pass
  def render(self):
    pygame.display.flip()
    pass
  def clear(self, color=(0, 0, 0)):
    self.window.fill(color)
    pass
  def close(self):
    self.running = False
    pygame.quit()
    pass
  pass
