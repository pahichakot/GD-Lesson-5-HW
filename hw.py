#Operate the ash with your arrows keys. Get it to touch the pikachu. See how many times the ash can do that before one minute
import random
import pgzrun

#dimensions
WIDTH = 600
HEIGHT = 500
TITLE = "Touch the pikachu!"

#create actors
ash = Actor("ash")
pikachu = Actor("pikachu")

ash.pos = 100,75
pikachu.pos = 200,200

#Score
score = 0
game_over = False

#draw actors and score on screen
def draw():
    #Non-moving actor - use blit
    screen.blit("land",(0,0))

    ash.draw()
    pikachu.draw()

    screen.draw.text("score = "+str(score), (20,20), fontsize = 30, color = "black")
    
    #At the end of game (one min)
    if game_over:
        screen.fill("light pink")
        screen.draw.text("Time is up! Your final score is "+str(score), midtop = (WIDTH/2, 10), fontsize = 30, color = "black")

#move pikachu to random positions
def place():
   pikachu.x = random.randint(20,380)
   pikachu.y = random.randint(20,380)

#Game
def update():
    global score

    #(0,0) = TOP LEFT of screen; NOT CENTER
    if keyboard.left:
        ash.x = ash.x -2
    if keyboard.right:
        ash.x = ash.x + 2
    if keyboard.up:
        ash.y = ash.y - 2
    if keyboard.down:
        ash.y = ash.y + 2
    
    #Colliderect = collision between TWO ACTORS
    if ash.colliderect(pikachu):
        score = score + 20
        place()

#Game over
def time_up():
    global game_over
    game_over = True

#Call game over after one min
clock.schedule(time_up, 60.0)

pgzrun.go()