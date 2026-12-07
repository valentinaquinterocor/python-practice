import turtle
screen = turtle.Screen()

# root = screen.getcanvas().winfo.toplevel()
# root.attributes("-topmost", True)

#a
manuelita = turtle.Turtle()
manuelita.shape("turtle")

manuelita.speed(1)
manuelita.pensize(6)

colors = ["green", "red", "yellow", "purple"]

for i in range(4):
    manuelita.color(colors[i])
    
    x_pos = -50 - (i * 30)
    y_pos = -50 + (i * 30)
    
    manuelita.penup()
    manuelita.goto(x_pos, y_pos)
    manuelita.pendown()
    
    manuelita.setheading(0)
    
    manuelita.forward(80)
    manuelita.left(90)
    manuelita.forward(80)
    manuelita.goto(x_pos, y_pos)
    

# manuelita.penup()
# manuelita.goto(-50, -50)
# manuelita.pendown()
# 
# manuelita.forward(100)
# manuelita.left(90)
# manuelita.forward(100)
# manuelita.goto(-50, -50)
