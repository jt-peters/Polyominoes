import turtle as t

#My usual sidelength = 35
#My Polyomino-Grey is = "#bababa"
#My Polyomino-Blue is "#4FC3F7"

offsetx = -300
offsety = -250

def draw(converted, sidelength, colour):
    t.hideturtle()
    t.width(2)
    t.speed("fastest")
    for (x, y) in converted:
        t.up()
        t.setpos(offsetx + sidelength*x, offsety + sidelength*y)
        t.begin_fill()
        t.fillcolor(colour)
        t.down()
        if (x, y - 1) in converted:
            t.up()
        else:
            t.down()
            t.width(2)
        t.goto(offsetx + sidelength*x + (sidelength), offsety + sidelength*y)
        if (x + 1, y) in converted:
            t.up()
        else:
            t.down()
            t.width(2)
        t.goto(offsetx + sidelength*x + (sidelength), offsety + sidelength*y + (sidelength))
        
        if (x, y + 1) in converted:
            t.up()
        else:
            t.down()
            t.width(2)
        t.goto(offsetx + sidelength*x, offsety + sidelength*y + (sidelength))
        
        if (x - 1, y) in converted:
            t.up()
        else:
            t.width(2)
            t.down()
        t.goto(offsetx + sidelength*x, offsety + sidelength*y)
        t.end_fill()

        t.up()
        t.goto(offsetx + sidelength*x + sidelength/2, offsety + sidelength*y + sidelength/2 - 4)
        t.down()
        t.begin_fill()
        t.fillcolor("black")
        t.circle(4, None, 12)
        t.end_fill()
        t.up()

    t.width(3)
    for (x, y) in converted:
        if (x + 1, y) in converted:
            t.up()
            t.goto(offsetx + sidelength*x + sidelength/2, offsety + sidelength*y + sidelength/2)
            t.down()
            t.goto(offsetx + sidelength*(x + 1) + sidelength/2, offsety + sidelength*y + sidelength/2)
            t.up()
        if (x, y + 1) in converted:
            t.up()
            t.goto(offsetx + sidelength*x + sidelength/2, offsety + sidelength*y + sidelength/2)
            t.down()
            t.goto(offsetx + sidelength*x + sidelength/2, offsety + sidelength*(y + 1) + sidelength/2)
            t.up()

def circ(x,y):
    t.up()
    t.goto(offsetx + sidelength*x, offsety + sidelength*y - 4)
    t.down()
    t.begin_fill()
    t.fillcolor("black")
    t.circle(4, None, 12)
    t.end_fill()
    t.up()

def line(x1,y1,x2,y2):
    t.width(2)
    t.up()
    t.goto(offsetx + sidelength*x1, offsety + sidelength*y1)
    t.down()
    t.goto(offsetx + sidelength*x2, offsety + sidelength*y2)
    t.up()

