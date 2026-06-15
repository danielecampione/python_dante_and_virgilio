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
EN: Enemy class for Dante & Virgilio
IT: Classe Enemy per Dante & Virgilio
"""
class Enemy:
    """
    EN: Class to manage enemies
    IT: Classe per gestire i nemici
    """
    
    def __init__(self, x: int, y: int, direction: int = -1):
        self.x = float(x)
        self.y = float(y)
        self.width = ENEMY_WIDTH
        self.height = ENEMY_HEIGHT
        self.vel_x = ENEMY_SPEED * direction
        self.vel_y = 0.0
        self.active = True
        self.on_ground = False
        self.direction = direction
        
    def update(self, platforms: List[Platform]):
        """
        EN: Updates the enemy's position
        IT: Aggiorna la posizione del nemico
        """
        if not self.active:
            return
            
        # EN: Apply gravity
        # IT: Applica la gravità
        if not self.on_ground:
            self.vel_y += GRAVITY
            if self.vel_y > MAX_FALL_SPEED:
                self.vel_y = MAX_FALL_SPEED
        
        # EN: Update position
        # IT: Aggiorna la posizione
        self.x += self.vel_x
        self.y += self.vel_y
        
        # EN: Check collisions with platforms
        # IT: Controlla le collisioni con le piattaforme
        self._check_collisions(platforms)
        
        # EN: Remove if it goes off-screen
        # IT: Rimuove se esce dallo schermo
        if (self.x < -self.width or self.x > SCREEN_WIDTH * 4 or
            self.y > SCREEN_HEIGHT + self.height):
            self.active = False
    
    def _check_collisions(self, platforms: List[Platform]):
        """
        EN: Checks collisions with platforms
        IT: Controlla le collisioni con le piattaforme
        """
        self.on_ground = False
        enemy_rect = self.get_rect()
        
        for platform in platforms:
            if platform.platform_type == "invisible":
                continue
                
            platform_rect = platform.get_collision_rect()
            
            if enemy_rect.collides_with(platform_rect):
                # EN: Vertical collision (landing)
                # IT: Collisione verticale (atterraggio)
                if self.vel_y > 0 and self.y < platform_rect.y:
                    self.y = platform_rect.y - self.height
                    self.vel_y = 0
                    self.on_ground = True
                # EN: Horizontal collision (change direction)
                # IT: Collisione orizzontale (cambio direzione)
                elif abs(self.vel_x) > 0:
                    if self.vel_x > 0:  # EN: Moving to the right
                                        # IT: Andando a destra
                        self.x = platform_rect.x - self.width
                    else:  # EN: Moving to the left
                           # IT: Andando a sinistra
                        self.x = platform_rect.x + platform_rect.width
                    self.vel_x = -self.vel_x  # EN: Change direction
                                              # IT: Cambia direzione
                    self.direction = -self.direction
    
    def get_rect(self) -> Rectangle:
        """
        EN: Returns the enemy's collision rectangle
        IT: Restituisce il rettangolo di collisione del nemico
        """
        return Rectangle(int(self.x), int(self.y), self.width, self.height)
    
    def draw(self, renderer, camera_x: float = 0):
        """
        EN: Draws the enemy
        IT: Disegna il nemico
        """
        if not self.active:
            return
            
        screen_x = int(self.x - camera_x)
        screen_y = int(self.y)
        
        # EN: Draw only if visible on screen
        # IT: Disegna solo se visibile sullo schermo
        if -self.width <= screen_x <= SCREEN_WIDTH:
            renderer.draw_rectangle(screen_x, screen_y, self.width, self.height, OCHRE)
