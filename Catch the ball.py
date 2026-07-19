import timeit

from ursina import *
import random

app = Ursina()

# Ground
ground = Entity(
    model='plane',
    scale=(15,1,15),
    color=color.green
)

# Basket
basket = Entity(
    model='cube',
    color=color.orange,
    scale=(2,0.5,1),
    position=(0,0.5,-5),
    collider="box"
)

# Falling Cube
cube = Entity(
    model='sphere',
    color=color.red,
    position=(0,8,-5),
    collider="box"
)

score = 0

score_text = Text(
    text="Score : 0",
    position=(-0.85,0.45),
    scale=2
)

def update():

    global score

    # Move basket
    if held_keys["left arrow"]:
        basket.x -= 5 * time.dt

    if held_keys["right arrow"]:
        basket.x += 5 * time.dt

    # Falling cube
    cube.y -= 4 * time.dt

    # Catch
    if basket.intersects(cube).hit:
        score += 1
        score_text.text = f"Score : {score}"

        cube.x = random.randint(-5,5)
        cube.y = 8

    # Miss
    if cube.y < -2:
        cube.x = random.randint(-5,5)
        cube.y = 8