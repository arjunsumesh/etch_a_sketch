from turtle import Turtle, Screen
tod = Turtle()
screen = Screen()

def move_forward():
    tod.forward(10)
def move_backwards():
    tod.backward(10)
def move_left():
    tod.left(10)
def move_right():
    tod.right(10)
def clear_sc():
    tod.clear()
    tod.penup()
    tod.home()
    tod.pendown()

screen.listen()
screen.onkey(move_forward,"w")
screen.onkey(move_backwards,"s")
screen.onkey(move_left,"a")
screen.onkey(move_right,"d")
screen.onkey(clear_sc, "c")
screen.exitonclick()