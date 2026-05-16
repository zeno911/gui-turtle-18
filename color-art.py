import colorgram
import turtle
import random

t = turtle.Turtle()
s = turtle.Screen()
turtle.setup(width=1600, height=1200)


turtle.colormode(255)

t.penup()
t.speed(0)
# Extract 6 colors from an image.
colors = colorgram.extract('image.jpg', 30)

rgb = []



for c in colors:
    rgb.append((c.rgb.r,c.rgb.g,c.rgb.b))


print(rgb)


def randcol():
    return random.choice(rgb)

t.setheading(225)
t.forward(450)
t.setheading(0)



dot_count = 340

for d in range(1, dot_count+1):
    t.dot(20,randcol())
    t.forward(40)
    if d % 20 == 0:
        t.setheading(90)
        t.forward(40)
        t.setheading(180)
        t.forward(20*40)
        t.setheading(0)    


s.exitonclick()













# # colorgram.extract returns Color objects, which let you access
# # RGB, HSL, and what proportion of the image was that color.
# first_color = colors[0]
# rgb = first_color.rgb # e.g. (255, 151, 210)
# hsl = first_color.hsl # e.g. (230, 255, 203)
# proportion  = first_color.proportion # e.g. 0.34

# # RGB and HSL are named tuples, so values can be accessed as properties.
# # These all work just as well:
# red = rgb[0]
# red = rgb.r
# saturation = hsl[1]
# saturation = hsl.s


