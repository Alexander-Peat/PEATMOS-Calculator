#PEATMOS Calculator (Peat's Electronic And Terrific Measuring Of Stuff Calculator)

from turtle import *
import time
import math

listen()

screen = Screen()
screen.setup(800, 800)
screen.bgcolor('black')
screen.title("PEATMOS Calculator")
screen.tracer(False)

x_axis = Turtle()
x_axis.color('white')
x_axis.shape('square')
x_axis.shapesize(stretch_wid = 40, stretch_len = 0.1)
x_axis.setheading(90)
screen.update()

x_axis_writer = Turtle()
#x_axis_writer.hideturtle()
x_axis_writer.color('white')
x_axis_writer.penup()
x_axis_writer.goto(-400, 0)
screen.update()

old_loc_x = -40

for loop in range(21):
    #time.sleep(2)
    x_axis_writer.write(old_loc_x)
    new_loc_x = old_loc_x + 4
    x_axis_writer.goto((new_loc_x * 10), 0)
    screen.update()
    old_loc_x = new_loc_x
    
x_axis_writer.hideturtle()

y_axis = Turtle()
y_axis.color('white')
y_axis.shape('square')
y_axis.shapesize(stretch_wid = 40, stretch_len = 0.1)
screen.update()

y_axis_writer = Turtle()
#x_axis_writer.hideturtle()
y_axis_writer.color('white')
y_axis_writer.penup()
y_axis_writer.goto(0, -400)
screen.update()

old_loc_y = -40

for loop in range(21):
    #time.sleep(2)
    y_axis_writer.write(old_loc_y)
    new_loc_y = old_loc_y + 4
    y_axis_writer.goto(0, (new_loc_y * 10))
    screen.update()
    old_loc_y = new_loc_y
    
y_axis_writer.hideturtle()

tracer = Turtle()
tracer.color('red')
tracer.penup()
tracer.goto(0, 0)
tracer.goto(-400, 400)
tracer.pendown()
screen.update()

sin_tracer = Turtle()
sin_tracer.color('blue')
sin_tracer.penup()
sin_tracer.goto(-400, 400)
sin_tracer.pendown()
screen.update()

sin_tracer_x = -400
sin_tracer_y = 0

#neg_tracer = Turtle()
#neg_tracer.color('red')
#neg_tracer.penup()
#neg_tracer.goto(0, 0)
#neg_tracer.pendown()
#screen.update()

#screen.tracer(True)

tracer_x = -400
tracer_y = 0

print("The formula is: y = a * x ^ b")
fuck_me = float(input("What is a? "))
exponent = float(input("What is b? "))
#fuck_me = 0.1
#exponent = 3

#why arent you working you piece of shit

for loop in range(800):
    tracer_y = (tracer_x ** exponent) * fuck_me
    #print(tracer_x, tracer_y)
    if loop == 0:
        tracer.penup()
        tracer.goto((tracer_x * 4), tracer_y)
        tracer.pendown()
    else:
        tracer.goto((tracer_x * 4), tracer_y)
    tracer_x += 1
    
print("Done!")

for loop in range(800):
    sin_tracer_y = math.sin(tracer_x * 50)
    if loop == 0:
        sin_tracer.penup()
        sin_tracer.goto((sin_tracer_x * 4), sin_tracer_y)
        sin_tracer.pendown()
    else:
        sin_tracer.goto((sin_tracer_x * 4), sin_tracer_y)
    sin_tracer_x += 1
    
print("Also done!")
    
#neg_tracer_x = 0
#neg_tracer_y = 0

#for loop in range(25):
    #neg_tracer_x += 1
    #neg_tracer_y = ((neg_tracer_x * 10) * 0.05) ** 2
    #neg_tracer.goto(-(neg_tracer_x * 40), (neg_tracer_y) * 40)
    
screen.update()

done()