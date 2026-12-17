import pgzrun
import os
import random
WIDTH = 800
HEIGHT = 600
os.environ["SDL_VIDEO_CENTERED"] = '1'
bugs = []
gaps = 0
xvalue2 = 0
gaps += 6
speed = 1
distance = WIDTH / gaps
for i in range(5):
    xvalue2 += distance
    bug = Actor("bug")
    bug.pos = (xvalue2,50)
    bugs.append(bug)
jet = Actor("jet")
jet.pos = (400,500)
bullets = []
score = 0
cooldown = 0.4
time = 0
message = ""
def draw():
    global bugs
    screen.clear()
    screen.fill("blue")
    for i in bugs:
        i.draw()
    jet.draw()
    for i in bullets:
        i.draw()
    screen.draw.text(str(score),(50,50),fontsize = 20,color = (42,231,54))
    screen.draw.text(message,(400,300),fontsize = 50,color = (242,124,34))
def update(dt):
    global jet, bullets, time, speed, score, message
    time += dt
    if keyboard.left:
        jet.x -= 10
    if keyboard.right:
        jet.x += 10
    if keyboard.space:
        if time >= cooldown:
            bullet = Actor("bullet")
            x = jet.x
            y = jet.y
            y -= 30
            bullet.pos = (x,y)
            bullets.append(bullet)
            time = 0
    for i in bullets:
        i.y -= 5
        if i.y == -100:
            bullets.remove(i)
    # for j in bugs:
    #     j.x += speed 
    #     if bugs[-1].x >= 800:
    #         j.y += 1
    #         j.x -= 1
    #     elif bugs[0].x <= 0:
    #         j.y += 1
    #         j.x -= 1
    info = False
    info1 = False
    if len(bugs) > 0:
        if bugs[-1].x >= 800:
            info = True
            speed = -1
        elif bugs[0].x <= 0:
            info1 = True
            speed = 1 
        for j in bugs:
            j.x += speed
            if info == True:
                j.y += 30
            elif info1 == True:
                j.y += 30     
            for i in bullets:
                if i.colliderect(j):
                    xvalue1 = random.randint(50,750)
                    bullets.remove(i)
                    bugs.remove(j)
                    score += 1
    if len(bugs) == 0:
        message = "Game over, you won"

 
   
            

pgzrun.go()