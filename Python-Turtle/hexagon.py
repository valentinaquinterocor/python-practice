import turtle
screen = turtle.Screen()

manuelita = turtle.Turtle()
manuelita.shape("turtle")

manuelita.speed(1)
print(manuelita.pensize(6))

for i in range(6):
    manuelita.forward(100)
    manuelita.left(60)