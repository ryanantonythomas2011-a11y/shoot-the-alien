import pgzrun
import random
HEIGHT=800
WIDTH=800
alien=Actor("alien")
def draw():
    screen.clear()
    screen.fill((0,0,0))
    alien.draw()
def move_alien():
    alien.x=random.randint(50,750)
    alien.y=random.randint(50,750)
def on_mouse_down(pos):
    if alien.collidepoint(pos):
        move_alien()
move_alien()
pgzrun.go()