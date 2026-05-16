from turtle import Turtle, Screen
import turtle
import random

import time

start_time = time.perf_counter()

# Your code here

s=Screen()
s.colormode(255)


t = Turtle()
t.speed(0)
t.width(5)


for i in range(1000000000000000):
    
    t.color(random.randint(0,255),random.randint(0,255),random.randint(0,255))
    t.forward(i)
    t.left(170)

    print(i)
    end_time = time.perf_counter()
    print(f"Elapsed time: {end_time - start_time:.6f} seconds")






end_time = time.perf_counter()
print(f"\n\Final time: {end_time - start_time:.6f} seconds")












turtle.done()