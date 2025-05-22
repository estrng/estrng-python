# https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Alone&url=worlds%2Ftutorial_en%2Falone.json


def move():
    return "disconsidered"


def turn_left():
    return "disconsidered"


def wall_on_right():
    return "disconsidered"


def wall_in_front():
    return "disconsidered"


def at_goal():
    return "disconsidered"


def turn_around():
    turn_left()
    turn_left()


def turn_right():
    turn_left()
    turn_left()
    turn_left()


turn_left()
move()
turn_right()
move()
turn_right()
move()
turn_right()
move()
turn_around()


# final version
def turn_right():
    turn_left()
    turn_left()
    turn_left()


def jump():
    turn_left()
    while wall_on_right():
        if wall_in_front():
            turn_left()
        if not at_goal():
            move()
    turn_right()
    move()
    turn_right()


while not at_goal():
    if wall_in_front():
        jump()
    else:
        move()
