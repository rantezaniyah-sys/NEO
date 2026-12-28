from pygame import draw

class graphics_2d:
  def __init__(self, window):
    self.window = window
    self.screen = window.window
    pass
  def rectangle(self, x, y, width, height, color):
    draw.rect(self.screen, color, (x, y, width, height))
    pass
  def circle(self, x, y, radius, color):
    draw.circle(self.screen, color, (x, y), radius)
    pass
  def line(self, x1, y1, x2, y2, color, width=1):
    draw.line(self.screen, color, (x1, y1), (x2, y2), width )
