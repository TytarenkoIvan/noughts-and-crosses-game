import turtle
pen = turtle.Turtle()
skren = turtle.Screen()
pen.speed(0)
turn = ["cross"]
cells = [None,None,None,None,None,None,None,None,None]
wina = None

skren.title("scrin")
skren.bgcolor("purple")
skren.setup(0.80, 0.80, 150, 80)
def transport(x, y):
    pen.penup()
    pen.goto(x,y)
    pen.pendown()

def square(x,y):
    for i in range(4):
        pen.forward(100)
        pen.left(90)

def line(x,y):
    for i in range(3):
        square(x,y)
        pen.forward(100)

def field(x,y):
    line(x,y)
    transport(x,y-100)
    line(x,y)
    transport(x,y-200)
    line(x,y)

def drawX(x,y):
    pen.color("red")
    transport(x, y)
    pen.goto(x+100,y+100)
    transport(x, y+100)
    pen.goto(x+100,y)
    
def drawO(x,y):
    pen.color("green")
    transport(x+55,y)
    for i in range(30):
        pen.left(12)
        pen.forward(10)

def check_win(object: str):
    global wina
    win = False
    draw_check = 0
    draw = False
    
    if cells[0] == object and cells[1] == object and cells[2] == object:#1 горизонталь
        win = True
    if cells[3] == object and cells[4] == object and cells[5] == object:#2 горизонталь
        win = True
    if cells[6] == object and cells[7] == object and cells[8] == object:#3 горизонталь
        win = True
    if cells[0] == object and cells[3] == object and cells[4] == object:#1 вертикаль
        win = True
    if cells[1] == object and cells[4] == object and cells[7] == object:#2 вертикаль
        win = True
    if cells[2] == object and cells[5] == object and cells[8] == object:#3 вертикаль
        win = True
    if cells[0] == object and cells[4] == object and cells[8] == object:#1 диагональ
        win = True
    if cells[2] == object and cells[4] == object and cells[6] == object:#2 диагональ
        win = True

    for i in cells:
        if i == None:
           break
        else:
           draw_check += 1
        if draw_check == 9:
           draw = True
    
    if draw == True:
       transport(0,200)
       pen.write(f"Draw!",align="center",font=("Time New Roman", 30 ))
       wina = 1 
    # Загатовка для ничьи. Почему то не работает. хотя вроде должна.

    if win == True:
        transport(0,200)
        pen.write(f"{object} winning!",align="center",font=("Time New Roman", 30 ))
        wina = 1
def button(x:float,y:float):
    check_X = None
    check_Y = None
    
    
    if 0 < x < 100:
        check_X = 0
        cell_index = 0
    elif 100 < x < 200:
        check_X = 100
        cell_index = 1
    elif 200 < x < 300:
        check_X = 200
        cell_index = 2
    
    if 0 < y < 100:
        check_Y = 0
    elif -100 < y < 0:
        check_Y = -100
        cell_index += 3
    elif -200 < y < -100:
        check_Y = -200
        cell_index += 6
    
    if wina != 1:
        if  check_X != None and check_Y != None:
            if cells[cell_index] == None:
                if turn[0] == "cross":
                    drawX(check_X,check_Y)
                    cells[cell_index] = "cross"
                    check_win("cross")
                    turn[0] = "zero"
                else:
                    drawO(check_X,check_Y)
                    cells[cell_index] ="zero"
                    check_win("zero")
                    turn[0] = "cross"

field(0,0)
pen.speed(3)
skren.listen()
skren.onclick(button,1)
skren.mainloop()

