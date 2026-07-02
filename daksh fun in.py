## Ques. 1
"""from turtle import*
speed(0)
bgcolor("black")
colors=['green','yellow']
hideturtle()
for i in range(122):
    goto(0,0)
    color(colors[i%2])
    forward(130)
    left(3)
    circle(40)
    forward(130)
    right(180)
done()"""

## Ques. 2
"""from turtle import*
import colorsys

speed(0)
bgcolor("black")
h=0
for i in range (16):
    for j in range (18):
        c=colorsys.hsv_to_rgb(h,1,1)
        color(c)
        h+=0.005
        rt(90)
        circle(150-j*6,90)
        lt(90)
        circle(150-j*6,90)
        rt(180)
    circle(40,2)
done()"""


## Ques. 3
"""from turtle import*
setposition(-60,0)
speed(0)
bgcolor('black')
colors=['orange','white']
pensize(2)
for i in range(150):
    color(colors[i%2])
    rt(i)
    circle(90,i)
    up()
    fd(i+50)
    down()
    rt(90)
    fd(i-65)
hideturtle()
done()"""

## Ques. 4
from turtle import*
tracer(3)
h=0.7
bgcolor('black')
pensize(2)

for i in range(190):
    c=colorsys.hsv_to_green(h,1,1)
    color(c)
    h+=0.004
    circle(190-i,90)
    lt(90)
    lt(20)
    circle(190-i,90)
    lt(18)
done()
