# pygame-snake

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Made with Pygame](https://img.shields.io/badge/Made%20with-Pygame--CE-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Stars](https://img.shields.io/github/stars/BRO-BESTIE15/pygame-snake?style=for-the-badge)
![Last Commit](https://img.shields.io/github/last-commit/BRO-BESTIE15/pygame-snake?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)
![Game](https://img.shields.io/badge/Game-Snake-FFD43B?style=for-the-badge&logo=python)


> A game inspired by the Modern & Rebooted Snake Game.



## Game

It's simple.
Just like traditional Nokia snake game.

Arrow keys / WASD for movement.
Eating food increases size.
Edge wrapping.
When snake eats itself it dies.

## Design

The screen size is 720 × 670 px.

The game area is 700 × 600 px, with a 50 px HUD at the bottom and 10 px border on every side.

The HUD displays the score.

The snake body coordinate idea was suggested by [@AryanTheIndoDev](https://github.com/AryanTheIndoDev).
I added more on it and used grid based coordinates for game tracking and px based for rendering.

A simple **RETRY** OR **QUIT** window overlay appears over the screen.

Sprites loading is seprated on [sprites.py](game/src/sprites.py).

Main code on [main.py](game/src/main.py)



## Setup

### Clone Repo

```bash
git clone https://github.com/bro-bestie15/pygame-snake.git
```

**OR** if gh cli tool installed 

```bash
gh repo clone BRO-BESTIE15/pygame-snake
```

### Open directory

```bash
cd pygame-snake
```

### Install requirements 

```bash
pip install pygame-ce 
```

### Run game

```bash
python game/src/main.py
```

## LICENSE


MIT [LICENSE](LICENSE)