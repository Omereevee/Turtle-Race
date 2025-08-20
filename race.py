import random,turtle
from turtle import Screen
from race_funct import TurtlesBlueprint

screen = Screen()


red_t = TurtlesBlueprint("red",  100)
orange_t = TurtlesBlueprint("orange", 50)
yellow_t = TurtlesBlueprint("yellow", 0)
green_t= TurtlesBlueprint("green", -50)
blue_t = TurtlesBlueprint("blue", -100)
purple_t = TurtlesBlueprint("purple", -150)
bet = screen.textinput("BET","Bet on a Turtle")

all_turtles = [red_t,orange_t,yellow_t,green_t,blue_t,purple_t]
gameover = False
while not gameover:
    for t in all_turtles:
        t.step()
        if t.myself.xcor() >= 300:
            print(f"the {t.color} turtle wins!!")
            if bet == t.color:
                print(f"you bet correctly you got 1 M dollars.:)")
            else:
                print("you lose:(")

            gameover=True

# red_t.start_race()
# orange_t.start_race()
# yellow_t.start_race()
# green_t.start_race()
# blue_t.start_race()
# purple_t.start_race()

turtle.exitonclick()