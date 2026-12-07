import turtle
screen = turtle.Screen()

#root = screen.getcanvas().winfo.toplevel()
#root.attributes("-topmost", True)

manuelita = turtle.Turtle()
manuelita.shape("turtle")

manuelita.speed(1)
print(manuelita.pensize(6))

size = 50

for t in range(4):
    for i in range(3):
        manuelita.forward(size)
        manuelita.left(120)
    size += 40