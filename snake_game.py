import turtle
import time
import random

delay = 0.225

#set up screen
window = turtle.Screen()
window.title("Snake Game")
window.bgcolor("dark green")
window.setup(width=600, height=600)
window.tracer(0)# turn off the animation on the screen

#snake head
head = turtle.Turtle()
head.speed(0)#animation of turtle model
head.shape("square")
head.color("black")
head.penup()# doesn't drawing anything
head.goto(0,0)# start position
head.direction = "stop"

#snake food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0,100)

segments = [] # list to keep track of snake body segments

#functions to move the snake
def go_up():
    head.direction ="up"
def go_down():
    head.direction = "down"
def go_left():
    head.direction = "left"
def go_right():
    head.direction = "right"



def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)
    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)
    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)
    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)
    
#keyboard bindings
window.listen()# listen to keyboard input
window.onkeypress(go_up, "w")
window.onkeypress(go_down, "s")
window.onkeypress(go_left, "a")
window.onkeypress(go_right, "d")


#main game loop
while True:
    window.update()# update the screen
    if head.distance(food) < 20:# check for collision with food
        #move food to random position
        x = random.randint(-290, 290)
        y = random.randint(-290, 290)
        food.goto(x, y)

        #add segment to snake body 
        segment = turtle.Turtle()
        segment.speed(0)
        segment.shape("square")
        segment.color("white")
        segment.penup()
        # Add the new segment to the list of segments
        segments.append(segment)

    #move the end segments first in reverse order
    for index in range(len(segments)-1, 0, -1):
        x = segments[index - 1].xcor()
        y = segments[index - 1].ycor()
        segments[index].goto(x, y)

    #move segment 0 to where the head is
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x, y)
    move()# call the move function
    time.sleep(delay)# control the speed of the game





window.mainloop()# keep the window open