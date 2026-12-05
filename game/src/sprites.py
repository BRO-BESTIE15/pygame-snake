from pathlib import Path

import pygame as pg

ASSETS = Path(__file__).resolve().parent.parent / 'assets' / 'Sprites'
SOUNDS = Path(__file__).resolve().parent.parent / 'assets' / 'Sounds'

body = pg.image.load(ASSETS / 'snake_body.png').convert_alpha()

head = {
    direction: pg.image.load(
        ASSETS / f'snake_head_{direction.lower()}.png'
    ).convert_alpha()
    for direction in ('UP', 'DOWN', 'LEFT', 'RIGHT')
}

tail = {
    direction: pg.image.load(
        ASSETS / f'snake_tail_{direction.lower()}.png'
    ).convert_alpha()
    for direction in ('UP', 'DOWN', 'LEFT', 'RIGHT')
}

def load_sprite(image, size):
    return pg.transform.scale(image, (size, size))


def load_sounds():
    """Load the game's sound effects when audio is available."""
    try:
        if not pg.mixer.get_init():
            pg.mixer.init()
        return {
            name: pg.mixer.Sound(SOUNDS / filename)
            for name, filename in {
                'food': 'food_pickup.ogg',
                'death': 'player_death.ogg',
                'start': 'game_start.ogg',
                'click': 'ui_click.ogg',
            }.items()
        }
    except pg.error:
        # Let the game run silently when no audio device is available.
        return {}


sounds = load_sounds()


def play_sound(name):
    sound = sounds.get(name)
    if sound is not None:
        sound.play()


