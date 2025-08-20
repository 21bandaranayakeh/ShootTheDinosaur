import pgzrun, random

TITLE = 'Good shot'
WIDTH = 500
HEIGHT = 500
message = ''
dinosaur = Actor('dinosaur')

def draw():
    screen.clear()
    screen.fill(color = (128, 0, 0))
    dinosaur.draw()
    screen.draw.text(message, center = (400, 10), fontsize = 30)

def place_dinosaur():
    dinosaur.x = random.randint(50, 500)
    dinosaur.y = random.randint(50, 500)

def on_mouse_down(pos):
    global message
    if dinosaur.collidepoint(pos):
        message = 'Good Shot'
        place_dinosaur()
    else:
        message = 'You missed'

place_dinosaur()
pgzrun.go()