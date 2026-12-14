import pygame, math
from . import var, text, util, graphics

def initialize():
  global emap, fmap, mmap, fspot
  global slist, rlist, toupdate

  emap = pygame.Surface(var.msize).convert_alpha()
  fmap = pygame.Surface(var.msize).convert_alpha()
  mmap = pygame.Surface(var.msize).convert_alpha()

  fspot = pygame.Surface((2*var.srad, 2*var.srad)).convert_alpha()
  fspot.fill(var.black)
  pygame.draw.circle(fspot, var.thinblue, (var.srad, var.srad), var.srad)

  slist = []
  slist.append(Factory((var.xm2 + 60, var.ym2), True))
  slist.append(Electric((var.xm2 - 60, var.ym2), True))
  rlist = set()
  toupdate = True

def update():
  global slist, rlist, toupdate, emap, fmap, mmap, fspot, rlist
  if not toupdate: return
  if len(rlist):
    rlist = list(rlist)
    rlist.sort()
    rlist.reverse()
    for r in rlist:
      slist.pop(r)
    rlist = set()
  while toupdate:
    toupdate = False
    for s in slist:
      s.updatefunctioning(slist)
  for s in slist:
    s.updatebuildspeed(slist)

  emap.fill(var.black)
  fmap.fill(var.black)
  mmap.fill(var.black)
  for s in slist:
    if s.isfactory():
      for p in s.spot:
        fmap.blit(fspot, p)
    elif s.iselectric():
      for x,y in s.spot:
        pygame.draw.circle(emap, var.thinyellow, (x+var.srad, y+var.srad), var.srad)
    elif s.takesspace():
      for x,y in s.spot:
        pygame.draw.circle(mmap, var.thinred, (x+var.srad, y+var.srad), var.srad)

def remove(x, y, r):
  global slist, rlist, toupdate
  for j in range(0, len(slist)):
    if util.mapdist((x, y), slist[j].pos) < r:
      rlist.add(j)
      toupdate = True

def toonear(x, y):
  global slist
  for j in range(0, len(slist)):
    if util.mapdist((x, y), slist[j].pos) < 32:
      return True
  return False

def infect(imap):
  global slist, rlist, toupdate
  for j in range(0, len(slist)):
    xs, ys = slist[j].pos
    if imap.get_at((xs % var.xm, ys % var.ym)) == var.grey:
      rlist.add(j)
      toupdate = True
def disinfect(amap):
  global slist
  amap.fill(var.white)
  for s in slist:
    if s.isshield():
      for x,y in s.spot:
        nx = (x + var.srad) // var.cell
        ny = (y + var.srad) // var.cell
        nr = s.r // var.cell
        pygame.draw.circle(amap, var.black, (nx, ny), nr, 1)

def buildspeedat(pos):
  return sum(struct.isfactory() and struct.withinrange(pos) for struct in slist)

def isfunctioningat(pos):
  return any(struct.iselectric() and struct.withinrange(pos) for struct in slist)
  

class Structure:
  def __init__(self, pos, imgname, btime):
    global toupdate
    self.pos = pos
    self.imgname = imgname
    self.xa, self.ya = pos
    self.buildtime = btime
    self.buildspeed = 0
    self.lastdraw = pygame.time.get_ticks()
    if btime > 0:
      self.buildfrac = 0
      self.finished = False
    else:
      self.buildfrac = 1
      self.finished = True
    toupdate = True
    img1 = graphics.loadimg(imgname)
    self.xr = img1.get_width() / 2
    self.yr = img1.get_height() / 2
    self.ir = int(self.xr * 1.7)
    self.functioning = False
    self.spot = set()
    a0 = int(math.floor(float(self.xa - var.srad) / var.xm))
    a1 = int(math.floor(float(self.xa + var.srad) / var.xm))
    b0 = int(math.floor(float(self.ya - var.srad) / var.ym))
    b1 = int(math.floor(float(self.ya + var.srad) / var.ym))
    for a in range(a0, a1+1):
      for b in range(b0, b1+1):
        x = self.xa - a * var.xm - var.srad
        y = self.ya - b * var.ym - var.srad
        self.spot.add((x,y))
    self.functiontime = 0

  def place(self, pv, pf, pm):
    xv, yv = pv
    xf, yf = pf
    xm, ym = pm
    xp, yp = self.pos
    self.xa = (xp + xv/2 - xf + (xm - xv)/2) % xm - (xm - xv)/2
    self.ya = (yp + yv/2 - yf + ym/2) % ym - ym/2
  def distanceto(self, other):
    return util.mapdist(self.pos, other.pos)

  def updatebuildspeed(self, others):
    if self.finished: return
    self.buildspeed = buildspeedat(self.pos)
  def updatefunctioning(self, others):
    global toupdate
    if not self.finished: return
    wasfunctioning = self.functioning
    self.functioning = isfunctioningat(self.pos)
    if wasfunctioning != self.functioning: toupdate = True

  def draw0(self, surf):
    pass
  def draw1(self, surf):
    global toupdate
    now = pygame.time.get_ticks()
    if not self.finished:
      self.buildfrac += self.buildspeed * float(now - self.lastdraw) / self.buildtime
      if self.buildfrac < 1:
        cr = pygame.draw.circle(surf, var.red, (self.xa, self.ya), self.ir)
        try:
          pygame.draw.arc(surf, var.green, cr, 1.571 - 6.283 * self.buildfrac, 1.571, self.ir-4)
          pygame.draw.arc(surf, var.green, cr, 1.53 - 6.283 * self.buildfrac, 1.571, self.ir-4)
          pygame.draw.circle(surf, var.black, (self.xa, self.ya), self.ir, 1)
        except:
          pass
        graphics.drawimg(self.imgname, (self.xa, self.ya), grey = True, surf = surf)
      else:
        self.finished = True
        self.functioning = self.iselectric()
        toupdate = True
      self.lastdraw = now
    if self.finished:
      if self.functioning:
        graphics.drawimg(self.imgname, (self.xa, self.ya), surf = surf)
        self.count(now - self.lastdraw)
        self.lastdraw = now
      else:
        graphics.drawimg(self.imgname, (self.xa, self.ya), grey = True, surf = surf)
  def count(self, dt):
    pass
    
  def isfactory(self):
    return False
  def iselectric(self):
    return False
  def takesspace(self):
    return True
  def isshield(self):
    return False

  def withinrange(self, pos):
    return util.mapdist(self.pos, pos) < self.radius


class Shield (Structure):
  def __init__(self, pos):
    Structure.__init__(self, pos, "shield", 1000 * var.btime['shield'])
    self.r = var.srad/2
    self.time0 = pygame.time.get_ticks()

  def draw0(self, surf):
    if not self.functioning: return
    theta = (pygame.time.get_ticks() - self.time0) / 400.
    pygame.draw.circle(surf, var.red, (self.xa, self.ya), self.r, 3)
    dx = int(math.floor(self.r * math.cos(theta) + 0.5))
    dy = int(math.floor(self.r * math.sin(theta) + 0.5))
    pygame.draw.line(surf, var.red, (self.xa + dx, self.ya + dy), (self.xa - dx, self.ya - dy), 2)
  def isshield(self):
    return self.functioning

class Mine (Structure):
  def __init__(self, pos, finished = False):
    if finished:
      Structure.__init__(self, pos, "mine", 0)
    else:
      Structure.__init__(self, pos, "mine", 1000*var.btime['mine'])
    self.clock = 0
  def count(self, dt):
    self.clock += dt
    while self.clock > 1000:
      self.clock -= 1000
      var.money += 0.1
class Electric (Structure):
  def __init__(self, pos, finished = False):
    if finished:
      Structure.__init__(self, pos, "electric", 0)
      self.functioning = True
    else:
      Structure.__init__(self, pos, "electric", 1000*var.btime['electric'])
    self.radius = 160
  def iselectric(self):
    return self.functioning
  def updatefunctioning(self, others):
    global toupdate
    if self.functioning or not self.finished: return
    self.functioning = True
    toupdate = True
  def takesspace(self):
    return False
    
class Factory (Structure):
  def __init__(self, pos, finished = False):
    if finished:
      Structure.__init__(self, pos, "factory", 0)
    else:
      Structure.__init__(self, pos, "factory", 1000*var.btime['factory'])
    self.radius = 160
  def isfactory(self):
    return self.functioning
  def takesspace(self):
    return False

class Launch (Structure):
  def __init__(self, pos):
    Structure.__init__(self, pos, "launch", 1000*var.btime['launch'])
    self.clock = 19999
  def count(self, dt):
    global toupdate
    self.clock -= dt
    if self.clock < 1000:
      self.functioning = False
      toupdate = True
      var.launching = True
  def draw1(self, surf):
    Structure.draw1(self, surf)
    if self.finished:
      ltext = text.smallfont.render(str(int(self.clock / 1000)), True, var.black)  
      surf.blit(ltext, (self.xa - ltext.get_width()/2, self.ya))
    
class Warhead (Structure):
  def __init__(self, pos):
    Structure.__init__(self, pos, "warhead", 1000*var.btime['warhead'])



