import math
from . import var

# Number closest to zero that's equal to a (mod n)
def zmod(a, n):
  return (a + n / 2) % n - n / 2

def mapdist(pos0, pos1):
  x0, y0 = pos0
  x1, y1 = pos1
  dx = zmod(x1 - x0, var.xm)
  dy = zmod(y1 - y0, var.ym)
  return math.hypot(dx, dy)

def approach(x, target, dx):
  if x <= target: return min(x + dx, target)
  return max(x - dx, target)


