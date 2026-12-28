import pygame

class window:
  def __init__(self, color=(0, 0, 0), width=1280, height=720, title="NEO Graphics"):
    pygame.init()
    pygame.display.gl_set_attribute(pygame.GL_DEPTH_SIZE, 24)
    self.width = width
    self.height = height
    self.title = title
    self.window = pygame.display.set_mode((self.width, self.height))
    pygame.display.set_caption(self.title)
    self.running = True
    self.clear(color)
    self.render()
    self.window = pygame.display.set_mode((width, height),  pygame.OPENGL | pygame.DOUBLEBUF)
    pass
  def render(self):
    pygame.display.flip()
    pass
  def clear_2d(self, color=(0, 0, 0)):
    from OpenGL.GL import glClearColor, glClear, GL_COLOR_BUFFER_BIT
    glClearColor(color[0] / 255, color[1] / 255,  color[2] / 255, 1)
    glClear(GL_COLOR_BUFFER_BIT)
    pass
  def clear_3d(self, color=(0, 0, 0)):
    from OpenGL.GL import glClearColor, glClear, GL_COLOR_BUFFER_BIT, GL_DEPTH_BUFFER_BIT
    glClearColor(color[0] / 255, color[1] / 255, color[2] / 255, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    pass
  def close(self):
    self.running = False
    pygame.quit()
    pass
  pass
