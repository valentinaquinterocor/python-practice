import turtle
screen = turtle.Screen()

manuelita = turtle.Turtle()
manuelita.shape("turtle")

manuelita.speed(1)
print(manuelita.pensize(6))
manuelita.color("pink")

manuelita.begin_fill()

manuelita.left(140)
manuelita.forward(100)
manuelita.circle(-50, 200)

manuelita.setheading(60)
manuelita.circle(-50, 200)
manuelita.forward(100)

manuelita.end_fill()
