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

from typing import Optional
from constants import *
from rectangle import Rectangle


"""
EN: Platform class for Dante & Virgilio.
Handles the platforms and the level elements.

IT: Classe Platform per Dante & Virgilio.
Gestisce le piattaforme e gli elementi del livello.
"""
class Platform:
    """
    EN: Class to represent a game platform
    IT: Classe per rappresentare una piattaforma del gioco
    """
    
    def __init__(self, x: int, y: int, width: int, height: int, 
                 platform_type: str = "normal", solid: bool = True):
        self.rect = Rectangle(x, y, width, height)
        self.platform_type = platform_type
        self.solid = solid
        self.destructible = False
        self.coins = 0  # EN: Number of coins contained (for blocks ?)
                        # IT: Numero di monete contenute (per blocchi ?)
        self.power_up = None  # EN: Type of power-up contained
                              # IT: Tipo di power-up contenuto
        self.hit_count = 0  # EN: Number of times it has been hit
                            # IT: Numero di volte che è stato colpito
        
        # EN: Set properties based on the type
        # IT: Imposta proprietà basate sul tipo
        self._set_type_properties()
    
    def _set_type_properties(self):
        """EN: Set the properties based on the platform type"""
        """IT: Imposta le proprietà basate sul tipo di piattaforma"""
        if self.platform_type == "ground":
            self.solid = True
            self.destructible = False
        elif self.platform_type == "brick":
            self.solid = True
            self.destructible = True  # EN: Destructible blocks (light brown)
                                      # IT: Blocchi distruggibili (marrone chiaro)
        elif self.platform_type == "power_brick":
            self.solid = True
            self.destructible = True  # EN: Special blocks that require 2 hits
                                      # IT: Blocchi speciali che richiedono 2 colpi
            self.power_up = "green_mushroom"  # EN: Contains growth power-up (green dot)
                                              # IT: Contiene power-up crescita (pallino verde)
        elif self.platform_type == "fire_brick":
            self.solid = True
            self.destructible = True  # EN: Special blocks that contain fire power-up
                                      # IT: Blocchi speciali che contengono power-up fuoco
            self.power_up = "fire_flower"  # EN: Contains fire power-up
                                           # IT: Contiene power-up fuoco
        elif self.platform_type == "solid_brick":
            self.solid = True
            self.destructible = False  # EN: Indestructible blocks (dark brown)
                                       # IT: Blocchi non distruggibili (marrone scuro)
        elif self.platform_type == "question":
            self.solid = True
            self.destructible = False
            self.coins = 1  # EN: ? Blocks contain coins or power-ups
                            # IT: Blocchi ? contengono monete o power-up
        elif self.platform_type == "pipe":
            self.solid = True
            self.destructible = False
        elif self.platform_type == "cloud":
            self.solid = False  # EN: Can be crossed from below
                                # IT: Si può attraversare dal basso
            self.destructible = False
        elif self.platform_type == "flag":
            self.solid = False  # EN: Does not block movement
                                # IT: Non blocca il movimento
            self.destructible = False
    
    def hit_from_below(self, player_mode: PlayerMode) -> Optional[str]:
        """EN: Handles the hit from below (Dante jumps and hits the block)"""
        """IT: Gestisce il colpo dal basso (Dante che salta e colpisce il blocco)"""
        if not self.solid:
            return None
        
        self.hit_count += 1
        
        if self.platform_type == "brick":
            # EN: Brick blocks are always destructible regardless of Dante's mode
            # IT: I mattoni brick sono sempre distruggibili indipendentemente dalla modalità di Dante
            self.destructible = True
            self._actually_broken = True  # EN: Marks as actually broken
                                          # IT: Contrassegna come effettivamente rotto
            return "break"
        
        elif self.platform_type == "power_brick":
            if self.hit_count == 1:
                # EN: First hit: releases power-up
                # IT: Primo colpo: rilascia power-up
                if self.power_up:
                    power_up = self.power_up
                    self.power_up = None
                    return power_up
                else:
                    return "bump"
            elif self.hit_count >= 2:
                # EN: Second hit: destroys the block
                # IT: Secondo colpo: distrugge il blocco
                self.destructible = True
                self._actually_broken = True  # EN: Marks as actually broken
                                              # IT: Contrassegna come effettivamente rotto
                return "break"
        elif self.platform_type == "fire_brick":
            if self.hit_count == 1:
                # EN: First hit: releases power-up
                # IT: Primo colpo: rilascia power-up
                if self.power_up:
                    power_up = self.power_up
                    self.power_up = None
                    return power_up
                else:
                    return "bump"
            elif self.hit_count >= 2:
                # EN: Second hit: destroys the block
                # IT: Secondo colpo: distrugge il blocco
                self.destructible = True
                self._actually_broken = True  # EN: Marks as actually broken
                                              # IT: Contrassegna come effettivamente rotto
                return "break"
        
        elif self.platform_type == "solid_brick":
            # EN:
            # Solid bricks can never be destroyed and always remain solid
            # Never modify destructible or solid properties for these blocks
            #
            # IT:
            # I blocchi solid_brick non possono mai essere distrutti e rimangono sempre solidi
            # Non modificare mai self.destructible o self.solid per questi blocchi
            return "bump"
        
        elif self.platform_type == "question":
            if self.coins > 0:
                self.coins -= 1
                if self.coins == 0:
                    self.platform_type = "used_question"  # EN: Empty block
                                                          # IT: Blocco vuoto
                return "coin"
            elif self.power_up:
                power_up = self.power_up
                self.power_up = None
                self.platform_type = "used_question"
                return power_up
        
        return "bump"  # EN: Normal hit sound
                       # IT: Suono di colpo normale
    
    def can_stand_on(self) -> bool:
        """EN: Checks if the player can stand on this platform"""
        """IT: Controlla se il giocatore può stare sopra questa piattaforma"""
        # EN: Destructible bricks are no longer solid once they have been destroyed
        # IT: I mattoncini distruggibili non sono più solidi quando sono stati distrutti
        if self.is_destroyed():
            return False
        return self.solid or self.platform_type == "cloud"
    
    def can_pass_through_from_below(self) -> bool:
        """
        EN: Checks whether it is possible to pass through from below
        IT: Controlla se si può passare attraverso dal basso
        """

        # EN: Clouds are always passable from below
        # IT: Le nuvole sono sempre attraversabili dal basso
        if self.platform_type == "cloud":
            return True
        # EN: Destructible bricks are passable from below once they have been destroyed
        # IT: I mattoncini distruggibili sono attraversabili dal basso quando sono stati distrutti
        if self.is_destroyed():
            return True
        return False
    
    def is_destroyed(self) -> bool:
        """EN: Checks if the platform has been destroyed"""
        """IT: Controlla se la piattaforma è stata distrutta"""
        if self.platform_type == "brick":
            # EN:
            # Brick blocks are destroyed only if they have been actually broken (destructible=True after a hit from big Dante)
            # They are not destroyed if they have only been hit by small Dante
            #
            # IT:
            # I mattoni brick sono distrutti solo se sono stati effettivamente rotti (destructible=True dopo colpo di Dante grande)
            # Non sono distrutti se sono stati solo colpiti da Dante piccolo
            return self.destructible and self.hit_count > 0 and hasattr(self, '_actually_broken')
        elif self.platform_type == "power_brick":
            return self.destructible and self.hit_count >= 2
        elif self.platform_type == "fire_brick":
            return self.destructible and self.hit_count >= 2
        elif self.platform_type == "solid_brick":
            # EN: Solid_brick blocks can never be destroyed
            # IT: I blocchi solid_brick non possono mai essere distrutti
            return False
        return False
    
    def get_collision_rect(self) -> Rectangle:
        """EN: Returns the rectangle for collisions"""
        """IT: Restituisce il rettangolo per le collisioni"""
        return self.rect
    
    def draw(self, renderer, camera_x: float = 0, graphics_mode: str = "very_low"):
        """EN: Draws the platform using the renderer"""
        """IT: Disegna la piattaforma usando il renderer"""
        # EN: Calculates position relative to the camera
        # IT: Calcola posizione relativa alla camera
        screen_x = int(self.rect.x - camera_x)
        screen_y = int(self.rect.y)
        
        # EN: Draws only if visible on the screen (with margin for optimization)
        # IT: Disegna solo se visibile sullo schermo (con margine per ottimizzazione)
        if -self.rect.width <= screen_x <= SCREEN_WIDTH:
            renderer.draw_platform(
                screen_x, screen_y, 
                self.rect.width, self.rect.height,
                self.platform_type,
                graphics_mode,
                world_x=self.rect.x
            )
