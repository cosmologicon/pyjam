import pygame, os
from functools import cache

def makegrey(img):
  img2 = img.copy()
  for x in range(0, img.get_width()):
    for y in range(0, img.get_height()):
      r, g, b, alf = img.get_at((x, y))
      img2.set_at((x, y), (r//3, g//3, b//3, alf))
  return img2

@cache
def loadimg(name, scale = 1, grey = False):
    if grey:
        return makegrey(loadimg(name, scale))
    if scale != 1:
        img = loadimg(name)
        w, h = img.get_size()
        return pygame.transform.scale(img, (scale * w, scale * h))
    path = os.path.join("img", f"{name}.png")
    return pygame.image.load(path).convert_alpha()

def drawimg(name, center, scale = 1, grey = False, surf = None):
    surf = surf or pygame.display.get_surface()
    img = loadimg(name, scale, grey)
    rect = img.get_rect(center = center)
    surf.blit(img, rect)

