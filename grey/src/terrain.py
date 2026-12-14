import pygame, math, random, threading
from . import var, text, graphics

class tthread (threading.Thread):
  def __init__(self, color1, color2, size, featuresize, saturation):
    threading.Thread.__init__(self)
    self.color1 = color1
    self.color2 = color2
    self.size = size
    self.fsize = featuresize
    self.nhill = int(size[0] * size[1] / self.fsize / self.fsize * saturation)
    self.map = pygame.Surface(size)
    self.done = False
  def getterrain(self):
    while not self.done: pass
    return self.map
  def run(self):
    hill = pygame.Surface((6*self.fsize, 6*self.fsize)).convert_alpha()
    hill.fill(var.black)
    self.map.fill(self.color1)
    for h in range(1, 30):
      color = (self.color2[0], self.color2[1], self.color2[2], h)
      r = int(self.fsize * math.sqrt(-2. * math.log(h/30.)))
      pygame.draw.circle(hill, color, (3*self.fsize, 3*self.fsize), r)
    sx, sy = self.size
    for k in range(0, self.nhill):
      s = random.randint(2*self.fsize, 6*self.fsize)
      px, py = random.randint(0, sx), random.randint(0, sy)
      for a in range(0, 1+int((px + s)/sx)):
        for b in range(0, 1+int((py + s)/sy)):
          self.map.blit(pygame.transform.scale(hill, (s,s)), (px-a*sx, py-b*sy))

    for a in (0, 1):
      for b in (0, 1):
        px, py = a * var.xm, b * var.ym
        graphics.drawimg("university", center = (px, py), surf = self.map)
        text.render_at(self.map, "Pastel University", (px, py + 60), fontsize = 12, color = var.black, centerx = True, centery = True)
    graphics.drawimg("city-hall", center = (var.xm2, var.ym2), surf = self.map)
    text.render_at(self.map, "City Hall", (var.xm2, var.ym2 + 60), fontsize = 12, color = var.black, centerx = True, centery = True)

    self.done = True

