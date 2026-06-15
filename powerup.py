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
EN: PowerUp class for Dante & Virgilio.
IT: Classe PowerUp per Dante & Virgilio.
"""
class PowerUp:
    """EN: Class to manage power-ups"""
    """IT: Classe per gestire i power-up"""
    
    def __init__(self, x: int, y: int, power_type: str = "green_mushroom", direction: int = -1):
        self.x = float(x)
        self.y = float(y)
        self.power_type = power_type
        self.vel_x = 2.0 * direction  # EN: Movement based on the passed direction
                                      # IT: Movimento basato sulla direzione passata
        self.vel_y = -25.0
        self.width = 16
        self.height = 16
        self.active = True
        self.on_ground = False
        
    def update(self, platforms: List[Platform]):
        """EN: Updates the position of the power-up"""
        """IT: Aggiorna la posizione del power-up"""
        if not self.active:
            return
            
        # EN: Applies gravity
        # IT: Applica gravità
        if not self.on_ground:
            self.vel_y += GRAVITY * 0.8
            if self.vel_y > MAX_FALL_SPEED:
                self.vel_y = MAX_FALL_SPEED
        
        # EN: Update position based on velocity
        # IT: Aggiorna la posizione in base alla velocità
        self.x += self.vel_x
        self.y += self.vel_y
        
        # EN: Check collisions with platforms
        # IT: Controlla le collisioni con le piattaforme
        self._check_collisions(platforms)
        
        # EN: Remove if it goes off screen
        # IT: Rimuove se esce dallo schermo
        if (self.x < -self.width or self.x > SCREEN_WIDTH * 4 or  # EN: Extended boundary for the level
                                                                  # IT: Limite esteso per il livello
            self.y > SCREEN_HEIGHT + self.height):
            self.active = False
    
    def _check_collisions(self, platforms: List[Platform]):
        """EN: Checks the collisions of the power-up with the platforms"""
        """IT: Controlla le collisioni del power-up con le piattaforme"""
        self.on_ground = False
        powerup_rect = Rectangle(int(self.x), int(self.y), self.width, self.height)
        
        for platform in platforms:
            if not platform.is_destroyed() and powerup_rect.collides_with(platform.get_collision_rect()):
                platform_rect = platform.get_collision_rect()
                
                # EN: Collision from above (landing)
                # IT: Collisione dall'alto (atterraggio)
                if (self.vel_y > 0 and 
                    powerup_rect.bottom - self.vel_y <= platform_rect.top + 5):
                    if platform.can_stand_on() and platform.platform_type != "cloud":
                        self.y = float(platform_rect.top - self.height)
                        self.vel_y = 0
                        self.on_ground = True
                
                # EN: Side collisions - change direction
                # IT: Collisioni laterali - cambia direzione
                elif self.vel_x > 0:  # EN: Moving right / IT: Movimento verso destra
                    # EN: Don't block if the power-up is above the block
                    # IT: Non bloccare se il power-up è sopra il blocco
                    powerup_is_above = powerup_rect.bottom <= platform_rect.top + 10
                    if (not platform.can_pass_through_from_below() and platform.platform_type != "cloud" and
                        powerup_rect.left - self.vel_x < platform_rect.left and
                        not powerup_is_above):
                        self.x = float(platform_rect.left - self.width)
                        self.vel_x = -abs(self.vel_x)  # EN: Change direction / IT: Cambia direzione
                elif self.vel_x < 0:  # EN: Moving left / IT: Movimento verso sinistra
                    # EN: Don't block if the power-up is above the block
                    # IT: Non bloccare se il power-up è sopra il blocco
                    powerup_is_above = powerup_rect.bottom <= platform_rect.top + 10
                    if (not platform.can_pass_through_from_below() and platform.platform_type != "cloud" and
                        powerup_rect.right - self.vel_x > platform_rect.right and
                        not powerup_is_above):
                        self.x = float(platform_rect.right)
                        self.vel_x = abs(self.vel_x)  # EN: Change direction / IT: Cambia direzione
    
    def get_rect(self) -> Rectangle:
        """
        EN: Returns the collision rectangle of the power-up
        IT: Restituisce il rettangolo di collisione del power-up
        """
        return Rectangle(int(self.x), int(self.y), self.width, self.height)
    
    def draw(self, renderer, camera_x: float = 0, graphics_mode: str = "very_low"):
        """
        EN: Draws the power-up
        IT: Disegna il power-up
        """
        if self.active:
            screen_x = int(self.x - camera_x)
            screen_y = int(self.y)
            # EN: Draw only if visible on screen
            # IT: Disegna solo se visibile sullo schermo
            if -self.width <= screen_x <= SCREEN_WIDTH:
                renderer.draw_powerup(screen_x, screen_y, self.width, self.height, self.power_type, graphics_mode)
