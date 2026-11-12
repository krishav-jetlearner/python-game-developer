import pgzrun
import random
WIDTH = 500
HEIGHT = 500
TITLE = "spell checker"
toprect = Rect(0,0,500,50)
questionbar = Rect(60,100,350,50)
skipbar = Rect(400,160,90,200)
answer_top = Rect(40,160,350,100)
answer_bottom = Rect(40,280,350,100)
timer = Rect(430,100,50,50)
time = 10
question_1 =[]
splitted_value = []
score = 0
gameover = False

def draw():
    screen.draw.filled_rect((toprect),("white"))
    screen.draw.filled_rect((questionbar),("blue"))
    screen.draw.filled_rect((skipbar),("green"))
    screen.draw.filled_rect((answer_top),("red"))
    screen.draw.filled_rect((answer_bottom),("red"))
    screen.draw.filled_rect((timer),("yellow"))
    screen.draw.textbox(("Welcome to spell checker"),toprect,color = ("black"),shadow = (1,1),scolor = ("grey"))
    screen.draw.textbox(("Skip"),skipbar,color = ("black"),angle = 90,shadow = (1,1),scolor = ("grey"))
    screen.draw.textbox((str(time)),timer,color = ("black"),shadow = (1,1),scolor = ("grey"))
    screen.draw.textbox((splitted_value[0]),questionbar,color = ("black"),shadow = (0.5,0.5),scolor = ("grey"))
    screen.draw.textbox((splitted_value[1]),answer_top,color = ("black"),shadow = (0.5,0.5),scolor = ("grey"))
    screen.draw.textbox((splitted_value[2]),answer_bottom,color = ("black"),shadow = (0.5,0.5),scolor = ("grey"))
    if gameover == True:
        screen.draw.filled_rect((toprect),("white"))
        screen.draw.textbox(("You finished spell checker"),toprect,color = ("black"),shadow = (1,1),scolor = ("grey"))
        screen.draw.textbox((str(score)),questionbar,color = ("black"),shadow = (1,1),scolor =("grey"))
def update():
    toprect.x -= 2
    if toprect.x == -500:
        toprect.x = 500

def time_schedule():
    global time
    if time > 0:
        time -= 1
def game_over():
    global time, gameover, splitted_value
    time = 0
    splitted_value = ["","","","","67"]
    gameover = True

def read():
    global question_1, splitted_value
    file = open(r"C:\Users\ahuja\OneDrive\Desktop\coding\python game developer\quizmaster\questionhomework.txt","r")
    for i in file:
        question_1.append(i)

def reading_list():
    global question_1, splitted_value
    random.shuffle(question_1)
    deleted_value = question_1.pop(0)
    splitted_value = deleted_value.split(",")
def on_mouse_down(pos):
    global score
    if answer_top.collidepoint(pos):
        if int(splitted_value[3]) == 1:
            score += 1
            answer_reading()
        else:
            game_over()
    if answer_bottom.collidepoint(pos):
        if int(splitted_value[3]) == 2:
            score += 1
            answer_reading()
        else:
            game_over()
    if skipbar.collidepoint(pos):
        answer_reading()

def answer_reading():
    global time
    if len(question_1) >= 1:
        reading_list()
    else:
        game_over()
read()
reading_list()
clock.schedule_interval(time_schedule,1)
pgzrun.go()