Grey, version 1
===============

Entry in PyWeek #6  <http://www.pyweek.org/6/>
Team: Universe Factory
Members: Cosmologicon (Christopher Night)


DEPENDENCIES:

You might need to install some of these before running the game:

  Python:     http://www.python.org/
  PyGame:     http://www.pygame.org/
  PyOpenGL:   http://pyopengl.sf.net/



RUNNING THE GAME:

On Windows or Mac OS X, locate the "run_game.pyw" file and double-click it.

Othewise open a terminal / console and "cd" to the game directory and run:

  python run_game.py



HOW TO PLAY THE GAME:

This game is based on my favorite doomsday scenario, the grey goo:
http://en.wikipedia.org/wiki/Grey_goo

Your planet has developed an infestation of nanoscopic robots, and you must survive long enough to escape (ie, launch a spaceship). To do this you must accrue enough resources by mining minerals. There are various structures you have to build, which interact with each other as described below.

Controls: Use the mouse. To build a structure, left-click on its picture above, and then left-click on where you want it to go on the map. Right-click to navigate to a point, or right-click and drag to drag the map.

Shortcut keys:
F - select to build a factory
E - select to build an electric power station
M - select to build a mineral mine
S - select to build a shield generator
L - select to build a launch site
W - select to build a warhead (not needed in this level, so don't bother)
R - select to remove buildings
U - jump to the university (ground zero of the outbreak)
C - jump to City Hall (your starting point, on the opposite side of the planet)
J - jump to cursor (same as right-click)
Esc or Q - quit

Buildings and their functions:

Factory: All structures (including other factories) must be in range of a factory to be built. If it's in range of two factories, it will be built twice as fast, and so on.

Electric power station: All structures (except power stations) must be in range of a power station to be operational once they're built. Being in range of two or more power stations confers no benefit.

Mine: An operational mine gives you one resource unit per 10 seconds.

Shield generator: This is the only way you have to hold off the approaching nano-robots.

Launch site: Get one of these operational and you win.

All buildings except factories and power stations are "land-using" buildings. That means you can't build any of them within range of each other. So typically, a building *must* be in range of a factory and a power station, and must *not* be in range of any other buildings. There are circles on the map to help you figure it all out.

Each building has a resource cost (which you must have available before you begin constructing the building) and a construction time (which assumes it's being built with only one factory). You can see what these are by pointing to their icons.


LICENSE:

All code and graphics (one exception) is by Christopher Night, and is placed in the Public Domain.

The blue-and-white fractal pattern used in one of the images is from Wikipedia, where it is given with a public domain license.

Font license: Asimovian: OFL. Odibee Sans: OFL. See the fonts subdirectory.

