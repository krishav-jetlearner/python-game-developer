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
message = ""
animation_list = []
all_actors = []
gameover = False
actors = ["batteryimg","bottleimg","chipsimg","plasticimg"]
level_actor = []
os.environ['SDL_VIDEO_CENTERED'] = '1'
def draw():
    global level_actor, xvalue, distance,actor, message
    screen.blit(("background2"),(0,0))
    xvalue = 0
    for i in all_actors:
        i.draw()
    if gameover == True:
        screen.blit(("background2"),(0,0))
        message = "Game over"
        screen.draw.text(message,center = (500,300),fontsize = 50,color = (235,184,193))
    if level == end_level:
        screen.blit(("background2"),(0,0))
        message = "YOU WON"
        screen.draw.text(message,center = (500,300),fontsize = 50,color = (41,75,125))
        
def update():
    global animation_list
    animation_list = []
    for i in all_actors:
        i.anchor = ("center","bottom")
        animation = animate(i,duration = 5, on_finished = game_over,y = 1000)
        animation_list.append(animation)
        if i.y > 600:
            game_over()
        
def make_actors():
    global actors, level, num, level_actor, distance, all_actors, xvalue
    level_actor = ["paperimg"]
    num = 0
    while num < level:
        choice_actors = random.choice(actors)
        level_actor.append(choice_actors)
        num += 1
    random.shuffle(level_actor)
    length = len(level_actor)
    gaps = length + 1
    distance = WIDTH / gaps
    for i in level_actor:
        xvalue += distance
        actor = Actor(i)
        actor.pos = (xvalue,50)
        all_actors.append(actor)
def game_over():
    global all_actors, gameover
    gameover = True
def on_mouse_down(pos):
    for i in all_actors:
      if i.collidepoint(pos):
            if "paperimg" in i.image:
                reset()
            else:
                game_over()
def reset():
    global level_actor, level, all_actors, animation_list
    level += 1
    if level <= end_level:
        level_actor = []
        animation_list = []
        all_actors = []
        make_actors()
make_actors()
print(level_actor)
pgzrun.go()