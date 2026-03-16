import turtle
wind=turtle.Screen()
wind.title("ping ping")
wind.bgcolor("pink")
wind.setup(width=800,height=600)
wind.tracer(0)

#madrab1
madrab1=turtle.Turtle()
madrab1.speed(0)
madrab1.shape("square")
madrab1.color("yellow")
madrab1.shapesize(stretch_wid=5,stretch_len=1)
madrab1.penup()
madrab1.goto(-350,0)

#madrab2
madrab2=turtle.Turtle()
madrab2.speed(0)
madrab2.shape("square")
madrab2.color("green")
madrab2.shapesize(stretch_wid=5,stretch_len=1)
madrab2.penup()
madrab2.goto(350,0)

#ball
madrab3=turtle.Turtle()
madrab3.speed(0)
madrab3.shape("square")
madrab3.color("black")
madrab3.penup()
madrab3.goto(0,0)
madrab3.dx=0.01
madrab3.dy=0.01

#move function
def madrab1_up():
    y=madrab1.ycor()
    y+=20
    madrab1.sety(y)

def madrab1_down():
    y=madrab1.ycor()
    y-=20
    madrab1.sety(y)
def madrab2_up():
    y=madrab2.ycor()
    y+=20
    madrab2.sety(y)

def madrab2_down():
    y=madrab2.ycor()
    y-=20
    madrab2.sety(y)

#keyboard
wind.listen()
wind.onkey(madrab1_up,"w")   
wind.onkey(madrab1_down,"s") 
wind.onkey(madrab2_up,"Up")   
wind.onkey(madrab2_down,"Down")     
while True:
    wind.update()
    #move ball
    madrab3.setx(madrab3.xcor()+madrab3.dx)
    madrab3.sety(madrab3.ycor()+madrab3.dy)
    #border check
    if madrab3.ycor() > 290:
        madrab3.sety(290)
        madrab3.dy *=-1


    if madrab3.ycor() <= -290:
        madrab3.sety(-290)
        madrab3.dy *=-1

    if madrab3.xcor() > 390:
        madrab3.goto(0,0)
        madrab3.dx *=-1 

    if madrab3.xcor() < -390:
        madrab3.goto(0,0)
        madrab3.dx *=-1            

    
    if (340 < madrab3.xcor() < 350) and \
       (madrab2.ycor() - 50 < madrab3.ycor() < madrab2.ycor() + 50):
        madrab3.dx *= -1

    if (-350 < madrab3.xcor() < -340) and \
       (madrab1.ycor() - 50 < madrab3.ycor() < madrab1.ycor() + 50):
        madrab3.dx *= -1