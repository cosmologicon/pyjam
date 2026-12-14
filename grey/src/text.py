import pygame, os
from functools import cache
from . import var, util

@cache
def getfont(fontname, fontsize):
  path = os.path.join("fonts", f"{fontname}.ttf")
  return pygame.font.Font(path, fontsize)

def initialize():
  global messages, tlastupdate
  messages = []
  tlastupdate = pygame.time.get_ticks()

class Message:
  Tfadein = var.tfade
  Tfadeout = var.tfade
  qwait = False  # Whether to wait until this is the top message in the queue.
  def __init__(self, words, color, pos):
    self.words = words
    self.color = color
    self.pos = pos
    self.alpha = 0
    self.fadein = True
    self.t = 0
    self.alive = True
    font = getfont("Asimovian", 18)
    self.surf = font.render(self.words, False, self.color)
    self.asurf = font.render(self.words, True, self.color)
    self.rect = self.surf.get_rect(center = pos)
  def update(self, dt):
    # If qwait is true, only advances when it's the first message in the queue.
    if self.qwait and self is not messages[0]: dt = 0
    self.t += dt
    alpha = 1 if self.fadein else 0
    self.alpha = util.approach(self.alpha, alpha, dt / self.Tfadein)
    if not self.fadein and self.alpha == 0:
      self.alive = False
  def render(self, screen):
    if self.alpha == 0: return
    if self.alpha == 1:
      screen.blit(self.asurf, self.rect)
    else:
      self.surf.set_alpha(int(255 * self.alpha))
      screen.blit(self.surf, self.rect)

class TimedMessage(Message):
  def update(self, dt):
    Message.update(self, dt)
    lifetime = var.tshow * self.rect.w
    if self.t > self.Tfadein + lifetime:
      self.fadein = False

class Dialog(TimedMessage):
  qwait = True

class Tip(Message):
  Tfadein = 0.1
  Tfadeout = 0.1
  qwait = True

def clear():
  del messages[:]

def adddialog(words, color, xc, yc):
  message = Dialog(words, color, (xc, yc))
  messages.append(message)
  return message

def addnotice(words):
  message = TimedMessage(words, var.black, (var.xv2, var.yv - 10))
  messages.append(message)
  return message

def addtip(tiptext):
  message = Tip(tiptext, var.black, (var.xv2, var.yv2 + 140))
  messages.append(message)
  return message

def render_at(screen, mtext, pos, fontname = "Asimovian", fontsize = 18, color = var.black, centerx = False, centery = False, alpha = 1):
  x, y = pos
  font = getfont(fontname, fontsize)
  if alpha < 1:
    surf = font.render(mtext, False, color)
    surf.set_alpha(int(255 * alpha))
  else:
    surf = font.render(mtext, True, color)
  rect = surf.get_rect(topleft = pos)
  if centerx: rect.centerx = x
  if centerx: rect.centery = y
  screen.blit(surf, rect)

def update(screen):
  global messages, tlastupdate
  now = pygame.time.get_ticks()
  dt = now - tlastupdate
  tlastupdate = now
  for message in messages:
    message.update(dt)
    message.render(screen)
  messages = [message for message in messages if message.alive]
  

