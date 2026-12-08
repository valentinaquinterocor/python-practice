import turtle

# Create the screen (the window the turtle draws in). Do not modify.
screen = turtle.Screen() 


# --- Setup code. Do not modify. ---
# Turtle draws inside a regular window. The two following lines
# find that window and make it stay on top of Thonny, so you can
# watch your drawing without it hiding behind other windows.
root = screen.getcanvas().winfo_toplevel()   # get the turtle window
root.attributes("-topmost", True)            # keep it in front
# --- End of setup code ---

# --- Enter your code here ---
t = turtle.Turtle()
screen.bgcolor('darkgrey')

rainbow = ['red', 'orange', 'yellow', 'green', 'blue', 'indigo', 'violet'] # what is this?
side_length_1 = 50
side_length_2 = 131
pen_size = 2

# how many times does this loop repeat?
for colour in rainbow:
    t.pensize(pen_size)
    t.color(colour)
    
    # what shape does this draw?
    t.forward(side_length_1)		# base
    t.left(101)					# exterior angle
    t.forward(side_length_2)		# right leg
    t.left(158)					# exterior angle
    t.forward(side_length_2)		# left leg which takes us back to beginning
    t.left(101)					# exterior angle
    
    # what happens with each subsequent drawing of the same shape?
    side_length_1 += 5
    side_length_2 += 5
    pen_size += 1 # what does this do to each subsequent shape?
        
    

