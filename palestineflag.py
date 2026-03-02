import turtle
t=turtle.Turtle()
t.penup()
name="PALESTINE"
c=["red","black","white","green"]
t.goto(-200,200)
screen = turtle.Screen()
screen.bgcolor("lightblue")
screen.title("Palestine Flag 🇵🇸")

for i in name:
        t.color(c[0])
        t.write(i,font=("Arial",30,"italic"))
        t.forward(30)
        c.append(c.pop(0)) 
t.pendown()


t.speed(0)
def rectangle(color,width,height):
        t.color(color)
        t.begin_fill()
        for i in range(2):
                t.forward(width)
                t.right(90)
                t.forward(height)
                t.right(90)
        t.end_fill()
t.penup()        
t.goto(-300,150) 
t.pendown() 

rectangle("black",500,100)

t.right(90)
t.forward(100)
t.left(90)

rectangle("white",500,100)

t.right(90) 
t.forward(100)
t.left(90)

rectangle("green",500,100)

t.penup()
t.goto(-300,150)
t.setheading(-90)
t.pendown()
t.color("red")
t.begin_fill()

for i in range(3):
    if i == 0:
        t.forward(300)
        t.left(126.87)
    elif i == 1:
        t.forward(250)
        t.left(106.26)
    else:
        t.forward(250)
        t.left(126.87)
t.end_fill()
t.hideturtle()
turtle.done()