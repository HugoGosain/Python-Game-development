import pgzrun
import random

WIDTH = 451
HEIGHT = 800

score = 0

gameover = False

cars = []

car = Actor("car")
car.pos=(random.randint(40,WIDTH-40),100)
car.speed = 5
cars.append(car)

racer = Actor("racer")
racer.pos=(WIDTH/2,HEIGHT-100)

def draw():
    global gameover
    if gameover:
        screen.fill("black")
        screen.draw.text(f"You have gained {score} total coins\nPress 'r' to restart!",center=(WIDTH/2,HEIGHT/2))
    screen.clear()
    screen.blit("racingbg",(0,0))
    racer.draw()
    for c in cars:
        c.draw()


def update():
    global cars,gameover
    if gameover == False:
        if keyboard.a or keyboard.left:
            racer.x = racer.x-5
        if keyboard.d or keyboard.right:
            racer.x = racer.x+5
        if racer.x < 50:
            racer.x=50
        if racer.x > 400:
            racer.x=400
        for c in cars:
            c.y=c.y+5
            if c.colliderect(racer):
                gameover = True





pgzrun.go()