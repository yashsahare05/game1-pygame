# PyGame Learning

A simple space shooter made while following the FreeCodeCamp pygame tutorial
(https://www.youtube.com/watch?v=FfWpgLFMI7w) to learn game development in Python.

![Screenshot](assets/screenshots/ss.png)

## About

You control a ship at the bottom of the screen and shoot at enemies moving
across the top. The enemies move side to side and drop down a row each time
they reach the edge. Hitting an enemy adds a point to your score and respawns
it at the top. The game ends when any enemy gets too close to the bottom.

It's a beginner project, so everything is in one file (`main.py`).

## Features

- Player movement kept inside the screen
- Six enemies that move side to side and step down
- One bullet on screen at a time
- Collision detection based on distance
- Score counter
- Background music plus shooting and explosion sounds
- Game over screen

## Project Structure

```
main.py          # game code
assets/
  actors/        # player, enemy and bullet sprites
  background/    # background image
  icons/         # window icon
  sounds/        # music and sound effects
  screenshots/   # README screenshot
```

## Run

```bash
pip install pygame
python main.py
```

## Controls

- `Left` / `A` – move left
- `Right` / `D` – move right
- `Space` – shoot
