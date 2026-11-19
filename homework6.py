import random
import pgzrun
import os
WIDTH = 1150
HEIGHT = 650
level = 1
end_level = 5
actors =["burger","fries"]
level_actor = []
distance = 0
xvalue = 0
num = 0
os.environ['SDL_VIDEO_CENTERED'] = '1'
def draw():
    global level_actor, xvalue, distance
    screen.blit(("homeworkbg"),(0,0))
    xvalue = 0
    for i in level_actor:
        xvalue += distance
        actor = Actor(i)
        actor.pos = (xvalue,50)
        actor.draw()
def make_actors():
    global level, num, actors, level_actor, distance
    level_actor = ["apple"]
    num = 0
    while num < level:
        choice_actors = random.choice(actors)
        level_actor.append(choice_actors)
        num +=1
    length = len(level_actor)
    gap = length + 1
    distance = WIDTH / gap
make_actors()
pgzrun.go()