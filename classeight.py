import pgzrun
import os
import random
WIDTH = 1150
HEIGHT = 650
level = 1
end_level = 5
num = 0
xvalue = 0
distance = 0
actors = ["batteryimg","bottleimg","chipsimg","plasticimg"]
level_actor = []
os.environ['SDL_VIDEO_CENTERED'] = '1'
def draw():
    global level_actor, xvalue, distance
    screen.blit(("background2"),(0,0))
    xvalue = 0
    for i in level_actor:
        xvalue += distance
        actor = Actor(i)
        actor.pos = (xvalue,50)
        actor.draw()
        print(xvalue)
def update():
    pass
def make_actors():
    global actors, level, num, level_actor, distance
    level_actor = ["paperimg"]
    num = 0
    while num < level:
        choice_actors = random.choice(actors)
        level_actor.append(choice_actors)
        num += 1
    length = len(level_actor)
    gaps = length + 1
    distance = WIDTH / gaps
make_actors()
print(level_actor)
pgzrun.go()