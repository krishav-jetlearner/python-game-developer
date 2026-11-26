import pgzrun
import os
import random
WIDTH = 800
HEIGHT = 600
os.environ["SDL_VIDEO_CENTERED"] = '1'
bug = Actor("bug")
bug.pos = (200,50)
jet = Actor("jet")
jet.pos = (400,500)
bullets = []
def draw():
    screen.clear()
    screen.fill("blue")
    bug.draw()
    jet.draw()
    for i in bullets:
        i.draw()
def update():
    global jet, bug, bullets
    if keyboard.left:
        jet.x -= 10
    if keyboard.right:
        jet.x += 10
    if keyboard.space:
        bullet = Actor("bullet")
        x = jet.x
        y = jet.y
        y -= 30
        bullet.pos = (x,y)
        bullets.append(bullet)
    for i in bullets:
        i.y -= 5
        if i.y == -100:
            bullets.remove(i)
    bug.y += 3
    if bug.y >= 650:
        xvalue = random.randint(50,750)
        bug.pos = (xvalue,50)
pgzrun.go()