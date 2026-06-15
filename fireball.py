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

from typing import List
from constants import *
from platform import Platform
from rectangle import Rectangle

"""
EN: Fireball class for Dante & Virgilio
IT: Classe Fireball per Dante & Virgilio
"""
class Fireball:
    """EN: Class to manage fireballs"""
    """IT: Classe per gestire le palle di fuoco"""
    
    def __init__(self, x: int, y: int, direction: Direction):
        self.x = float(x)
        self.y = float(y)
        self.direction = direction
        self.vel_x = FIREBALL_SPEED if direction == Direction.RIGHT else -FIREBALL_SPEED
        self.vel_y = -2  # EN: Slight upward arc
                         # IT: Leggero arco verso l'alto
        self.active = True
        self.bounce_count = 0
        self.max_bounces = 3
    
    def update(self, platforms: List[Platform]):
        """Aggiorna la posizione della palla di fuoco"""
        if not self.active:
            return
        
        # EN: Apply gravity to the fireball
        # IT: Applica la gravità alla palla di fuoco
        self.vel_y += GRAVITY * 0.5  # EN: Reduced gravity for fireballs
                                     # IT: Gravità ridotta per le palle di fuoco

        # EN: Updates position
        # IT: Aggiorna la posizione
        self.x += self.vel_x
        self.y += self.vel_y
        
        # EN: Checks collisions with platforms
        # IT: Controlla le collisioni con le piattaforme
        fireball_rect = Rectangle(int(self.x) - FIREBALL_SIZE//2, 
                                 int(self.y) - FIREBALL_SIZE//2,
                                 FIREBALL_SIZE, FIREBALL_SIZE)
        
        for platform in platforms:
            if platform.get_collision_rect().collides_with(fireball_rect):
                # EN: Fireballs do not collide with clouds
                # IT: Le palle di fuoco non collidono con le nuvole
                if platform.platform_type != "cloud":
                    if self.vel_y > 0:  # EN: Hits from above
                                        # IT: Colpisce dall'alto
                        self.vel_y = -abs(self.vel_y) * 0.7  # EN: Bounce
                                                             # IT: Rimbalzo
                        self.bounce_count += 1
                        if self.bounce_count >= self.max_bounces:
                            self.active = False
                        break
        
        # EN: Removes if it goes too far outside the game world (not just off-screen)
        #     Uses a wider margin to allow fireballs to exist outside the screen
        # IT: Rimuove se esce troppo lontano dal mondo di gioco (non solo dallo schermo)
        #     Usa un margine più ampio per permettere alle palle di fuoco di esistere fuori schermo
        world_margin = SCREEN_WIDTH * 2  # EN: Margin of 2 screens
                                         # IT: Margine di 2 schermi
        if (self.x < -world_margin or self.x > world_margin * 3 or
            self.y > SCREEN_HEIGHT + FIREBALL_SIZE):
            self.active = False
    
    def get_rect(self) -> Rectangle:
        """EN: Returns the collision rectangle"""
        """IT: Restituisce il rettangolo di collisione"""
        return Rectangle(int(self.x) - FIREBALL_SIZE//2, 
                        int(self.y) - FIREBALL_SIZE//2,
                        FIREBALL_SIZE, FIREBALL_SIZE)
    
    def draw(self, renderer, camera_x: float = 0):
        """EN: Draws the fireball"""
        """IT: Disegna la palla di fuoco"""
        if self.active:
            screen_x = int(self.x - camera_x)
            screen_y = int(self.y)
            # EN: Draws only if visible on the screen
            # IT: Disegna solo se visibile sullo schermo
            if -FIREBALL_SIZE <= screen_x <= SCREEN_WIDTH:
                renderer.draw_fireball(screen_x, screen_y, FIREBALL_SIZE, FIREBALL_SIZE)
