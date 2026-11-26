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
message = ""
all_actors = []
animation_list = []
gameover = False
os.environ['SDL_VIDEO_CENTERED'] = '1'
def draw():
    global level_actor, xvalue, distance, message
    screen.blit(("homeworkbg"),(0,0))
    xvalue = 0
    for i in all_actors:
        i.draw()
    if gameover == True:
        message = "Game Over"
        screen.draw.text(message,center = (500,300),fontsize = 50,color = (235,184,193))

def update():
    global animation_list
    animation_list = []
    for i in all_actors:
        i.anchor = ("center","bottom")
        animation = animate(i,duration = 5,on_finished = game_over,y = 1000)
        if i.y > 600:
            game_over()
def make_actors():
    global level, num, actors, level_actor, distance, xvalue
    level_actor = ["apple"]
    num = 0
    while num < level:
        choice_actors = random.choice(actors)
        level_actor.append(choice_actors)
        num +=1
    length = len(level_actor)
    gap = length + 1
    distance = WIDTH / gap
    for i in level_actor:
        xvalue += distance
        actor = Actor(i)
        actor.pos = (xvalue,50)
        all_actors.append(actor)
def game_over():
    global gameover
    gameover = True
def on_mouse_down(pos):
    for i in all_actors:
        if i.collidepoint(pos):
            if "apple" in i.image:
                reset()
            else:
                game_over()
def reset():
    global level, level_actor, all_actors, animation_list
    level += 1

make_actors()
pgzrun.go()