
import turtle,random

class TurtlesBlueprint:
    def __init__(self,color,x):
        self.color = color
        self.myself = turtle.Turtle()
        self.x = x
        self.myself.shape("turtle")
        self.myself.penup()
        self.myself.color(self.color)
        self.myself.goto(-300,self.x)

    def step(self):
        self.myself.forward(random.randint(5,10))




