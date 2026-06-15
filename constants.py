#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EN:
Dante & Virgilio - Python Object-Oriented Version
Built with object-oriented architecture and Pillow

Author: D. Campione


IT:
Dante & Virgilio - Versione Python Object-Oriented
Realizzato con architettura object-oriented e Pillow

Autore: D. Campione
"""

from enum import Enum

"""
EN: Game constants of the game Dante & Virgilio
IT: Costanti del gioco Dante & Virgilio
"""

# EN: Screen constants
# IT: Costanti dello schermo
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# EN: Player constants
# IT: Costanti del giocatore
PLAYER_WIDTH = 32
PLAYER_HEIGHT = 32

# EN: Physics Constants (Realistic)
# IT: Costanti Fisiche (Realistiche)
GRAVITY_ACCEL = 9.81      # m/s^2
PLAYER_MASS = 75.0        # kg
JUMP_FORCE = 5365.0       # Newtons (Force applied for 1 frame to achieve jump)
TERMINAL_VELOCITY = 0.51  # m/s
WALK_SPEED = 0.30         # m/s
RUN_SPEED = 0.40          # m/s

# EN: Conversion Factor
# IT: Fattore di Conversione
# EN: Calculated to maintain the original gravity of 4.8 px/frame^2
# IT: Calcolato per mantenere la gravità originale di 4.8 px/frame^2
# Original GRAVITY = 4.8 px/frame^2
# 4.8 * 60 * 60 = 17280 px/s^2
# PIXELS_PER_METER = 17280 / 9.81 = 1761.4678...
PIXELS_PER_METER = (4.8 * FPS * FPS) / GRAVITY_ACCEL

# EN: Derived Game Constants
# IT: Costanti di Gioco Derivate
PLAYER_SPEED = WALK_SPEED * PIXELS_PER_METER / FPS          # ~9 px/frame
PLAYER_RUN_SPEED = RUN_SPEED * PIXELS_PER_METER / FPS       # ~12 px/frame
# EN: Jump velocity: v = (F/m) * t
# IT: Velocità di salto: v = (F/m) * t
JUMP_VELOCITY = - (JUMP_FORCE / PLAYER_MASS) * (1/FPS) * PIXELS_PER_METER / FPS # ~-35 px/frame
GRAVITY = GRAVITY_ACCEL * PIXELS_PER_METER / (FPS * FPS)    # 4.8 px/frame^2
MAX_FALL_SPEED = TERMINAL_VELOCITY * PIXELS_PER_METER / FPS # ~15 px/frame

# EN: Colors (RGB)
# IT: Colori (RGB)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
BROWN = (139, 69, 19)
SKY_BLUE = (135, 206, 235)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
OCHRE = (204, 119, 34)

# EN: Controls
# IT: Controlli
KEY_LEFT = 'left'
KEY_RIGHT = 'right'
KEY_UP = 'up'
KEY_DOWN = 'down'
KEY_CTRL = 'ctrl'
KEY_SPACE = 'space'
KEY_ESC = 'escape'

class PlayerState(Enum):
    """
    EN: Player states
    IT: Stati del giocatore
    """
    ON_GROUND = 0
    JUMPING = 1
    FALLING = 2

class PlayerMode(Enum):
    """
    EN: Player modes
    IT: Modalità del giocatore
    """
    SMALL = 0
    LARGE = 1
    FIRE = 2

class Direction(Enum):
    """
    EN: Movement directions
    IT: Direzioni del movimento
    """
    LEFT = 0
    RIGHT = 1

class GameState(Enum):
    """
    EN: Game states
    IT: Stati del gioco
    """
    MENU = 0
    PLAYING = 1
    PAUSED = 2
    GAME_OVER = 3

# EN: Platform constants
# IT: Costanti delle piattaforme
PLATFORM_HEIGHT = 20
GROUND_HEIGHT = 50

# EN: Animation constants
# IT: Costanti di animazione
ANIMATION_SPEED = 8
MAX_ANIMATION_FRAMES = 2

# EN: Fire constants
# IT: Costanti del fuoco
FIREBALL_SPEED = 8
FIREBALL_SIZE = 8
MAX_FIREBALLS = 2

# EN: Enemy constants
# IT: Costanti del nemico
ENEMY_WIDTH = 24
ENEMY_HEIGHT = 24
ENEMY_SPEED = 2