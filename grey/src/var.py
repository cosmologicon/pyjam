# handy variable declarations

# map size in pixels
msize = xm, ym = 2000, 2000
xm2, ym2 = xm//2, ym//2

# viewport size
vsize = xv, yv = 720, 540
xv2, yv2 = xv//2, yv//2

# fadein time for text
tfade = 800
# duration to show text for, in milliseconds per pixel
tshow = 3

# size of one CA cell in pixels
cell = 4
# radius of initial nanobot infestation
carad = 6
# duration of one generation (milliseconds)
gen = 2000

# radius of influence of structures
srad = 160

# money you got!
money = 50

stype = ('factory', 'electric', 'mine', 'shield', 'launch', 'warhead')
# name of buildings
bname = { 'mine': "Ore mine", 'factory': "Building factory", 'electric': "Electricity plant",
  'shield': "Shield generator", 'launch': "Spaceship launch platform", 'warhead': "Surface-to-orbit warhead" }
# cost for buildings
cost = { 'mine': 5, 'factory': 20, 'electric': 20, 'shield': 20, 'launch': 500, 'warhead': 200 }
# build time for buildings
btime = { 'mine': 8, 'factory': 10, 'electric': 10, 'shield': 30, 'launch': 600, 'warhead': 200 }

#cost['launch'] = 1
#btime['launch'] = 2

launching = False

# colors
black = 0, 0, 0, 0
grey = 64, 64, 64, 255
white = 255, 255, 255, 255
red = 255, 64, 64, 255
green = 64, 255, 64, 255
terrain1 = 128, 255, 64
terrain2 = 128, 64, 255
thinyellow = 255, 255, 0, 40
thinblue = 64, 0, 255, 40
thinred = 255, 64, 64, 40
thingrey = 64, 64, 64, 40


DEBUG = True

