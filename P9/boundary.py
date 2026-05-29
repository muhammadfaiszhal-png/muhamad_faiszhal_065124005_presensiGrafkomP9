from ursina import *
from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()

ground = Entity(
    model = 'plane',
    collider = 'box',
    scale = 65,
    texture = 'grass',
    texture_scale = (4, 4)
)

# ===== WALLS =====
wall1 = Entity(
    model='cube',
    color=color.azure,
    scale=(1, 5, 65),
    position=(32, 2.5, 0),
    collider='box'
)

wall2 = Entity(
    model='cube',
    color=color.azure,
    scale=(1, 5, 65),
    position=(-32, 2.5, 0),
    collider='box'
)

wall3 = Entity(
    model='cube',
    color=color.azure,
    scale=(65, 5, 1),
    position=(0, 2.5, 32),
    collider='box'
)

wall4 = Entity(
    model='cube',
    color=color.azure,
    scale=(65, 5, 1),
    position=(0, 2.5, -32),
    collider='box'
)

player = FirstPersonController()

app.run()