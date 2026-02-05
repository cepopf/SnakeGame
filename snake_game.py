import turtle
import time
import random

delay = 0.1

#score
score = 0
high_score = 0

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


#pen
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Score: 0", align="center", font=("Courier", 24, "normal"))

#functions to move the snake
def go_up():
    if head.direction != "down":
        head.direction ="up"
def go_down():
    if head.direction != "up":
        head.direction = "down"
def go_left():
    if head.direction != "right":
        head.direction = "left"
def go_right():
    if head.direction != "left":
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

    #check for collision with the border
    if head.xcor()>290 or head.xcor()<-290 or head.ycor()>290 or head.ycor()<-290:
        time.sleep(1)
        head.goto(0,0)
        head.direction = "stop"

        #hide the segments
        for segment in segments:
            segment.goto(1000, 1000) # move off-screen
        #clear the segments list
        segments.clear()
        score = 0
        pen.clear()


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

        #increase score
        score += 1
        pen.clear()
        pen.write("Score: {}".format(score), align="center", font=("Courier", 24, "normal"))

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


    #check for head collision with body segments
    for segment in segments:
        if segment.distance(head) < 20:
            time.sleep(1)
            head.goto(0,0)
            head.direction = "stop"
            #hide the segments
            for segment in segments:
                segment.goto(1000, 1000) # move off-screen
            #clear the segments list
            segments.clear()
            score = 0
            pen.clear()
    time.sleep(delay)# control the speed of the game





window.mainloop()# keep the window open