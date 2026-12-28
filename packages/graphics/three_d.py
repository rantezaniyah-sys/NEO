from OpenGL.GL import *
from OpenGL.GLU import *

class graphics_3d:
  def __init__(self, window):
    self.window = window
    self.screen = window.window
    pass
  def clear(self, color=(0, 0, 0)):
    glClearColor(color[0] / 255, color[1] / 255, color[2] / 255, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    pass
  def enable_depth(self):
    glEnable(GL_DEPTH_TEST)
    pass
  def set_perspective(self, fov=45, near=0.1, far=100):
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(fov, self.window.width / self.window.height, near, far)
    glMatrixMode(GL_MODELVIEW)
    pass
  def translate(self, x, y, z):
    glTranslatef(x, y, z)
    pass
  def rotate(self, angle, x, y, z):
    glRotatef(angle, x, y, z)
    pass
  def scale(self, x, y, z):
    glScalef(x, y, z)
    pass
  pass
