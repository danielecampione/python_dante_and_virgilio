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

from typing import List, Tuple, Optional
from constants import *
from platform import Platform
from rectangle import Rectangle
from level import Level
from clear_sky import ClearSky
from grass import Grass
from goal_flag import GoalFlag

"""
EN: Level1 class for Dante & Virgilio.
IT: Classe Level1 per Dante & Virgilio.
"""
class Level1(Level):
    """
    EN: Class for Level 1.
    IT: Classe per il Livello 1.
    """
    
    def __init__(self):
        super().__init__(level_number=1)
        
    def _create_level(self):
        """
        EN: Creates the platforms for Level 1.
        IT: Crea le piattaforme per il Livello 1.
        """
        # EN: Call the base method to create the base ground.
        # IT: Chiama il metodo base per creare il terreno di base.
        super()._create_level()
        
        # EN: Grass ground extensions throughout the level.
        # IT: Estensioni del terreno erboso lungo il livello.
        ground_extensions_data = [
            (SCREEN_WIDTH, SCREEN_HEIGHT - GROUND_HEIGHT, SCREEN_WIDTH * 3, GROUND_HEIGHT),
            # EN: 100px gap for mandatory jump, then final ground
            # IT: Gap di 100px per salto obbligatorio, poi terreno finale
            (SCREEN_WIDTH * 4 + 100, SCREEN_HEIGHT - GROUND_HEIGHT, 400, GROUND_HEIGHT),
        ]
        
        # EN: Platforms and obstacles of the complete level
        # IT: Piattaforme e ostacoli del livello completo
        platforms_data = [
            # EN: Initial section (0-800px)
            # IT: Sezione iniziale (0-800px)
            (200, SCREEN_HEIGHT - 150, 200, PLATFORM_HEIGHT, "brick"),
            (250, SCREEN_HEIGHT - 200, 32, 32, "question"),
            (282, SCREEN_HEIGHT - 200, 32, 32, "brick"),
            (314, SCREEN_HEIGHT - 200, 32, 32, "power_brick"),
            (346, SCREEN_HEIGHT - 200, 32, 32, "question"),
            (600, SCREEN_HEIGHT - 150, 64, 100, "pipe"),
            
            # EN: Central section (700-1500px)
            # IT: Sezione centrale (700-1500px)
            (800, SCREEN_HEIGHT - 200, 128, PLATFORM_HEIGHT, "brick"),
            (1100, SCREEN_HEIGHT - 150, 64, 100, "pipe"),
            (1200, SCREEN_HEIGHT - 300, 100, PLATFORM_HEIGHT, "solid_brick"),
            (1250, SCREEN_HEIGHT - 350, 32, 32, "question"),
            (1350, SCREEN_HEIGHT - 200, 96, PLATFORM_HEIGHT, "brick"),
            
            # EN: Advanced section (1500-2300px)
            # IT: Sezione avanzata (1500-2300px)
            (1400, SCREEN_HEIGHT - 150, 32, 32, "brick"),
            (1500, SCREEN_HEIGHT - 200, 200, PLATFORM_HEIGHT, "solid_brick"),
            (1550, SCREEN_HEIGHT - 330, 32, 32, "question"),
            (1582, SCREEN_HEIGHT - 330, 32, 32, "brick"),
            (1614, SCREEN_HEIGHT - 330, 32, 32, "brick"),
            (1646, SCREEN_HEIGHT - 330, 32, 32, "question"),
            (1790, SCREEN_HEIGHT - 300, 32, 32, "question"),
            (1900, SCREEN_HEIGHT - 400, 64, PLATFORM_HEIGHT, "solid_brick"),
            (1920, SCREEN_HEIGHT - 530, 32, 32, "fire_brick"),  # EN: Fire power-up in the level
                                                                # IT: Power-up fuoco nel livello
            (2000, SCREEN_HEIGHT - 150, 64, 120, "pipe"),
            (2250, SCREEN_HEIGHT - 150, 160, PLATFORM_HEIGHT, "solid_brick"),
            (2100, SCREEN_HEIGHT - 320, 160, PLATFORM_HEIGHT, "brick"),
            (2150, SCREEN_HEIGHT - 370, 32, 32, "question"),
            (2214, SCREEN_HEIGHT - 370, 32, 32, "question"),
            
            # EN: Final section (2400-3200px)
            # IT: Sezione finale (2400-3200px)
            (2400, SCREEN_HEIGHT - 200, 32, 32, "solid_brick"),
            (2500, SCREEN_HEIGHT - 280, 200, PLATFORM_HEIGHT, "solid_brick"),
            (2550, SCREEN_HEIGHT - 330, 32, 32, "question"),
            (2800, SCREEN_HEIGHT - 150, 64, 140, "pipe"),
            (2900, SCREEN_HEIGHT - 350, 128, PLATFORM_HEIGHT, "brick"),
            (2950, SCREEN_HEIGHT - 400, 32, 32, "question"),
            (3050, SCREEN_HEIGHT - 150, 64, 100, "pipe"),  # EN: Final pipe moved onto solid ground
                                                           # IT: Tubo finale spostato su terreno solido
        ]
        
        # EN: Cumulus clouds data (fair-weather clouds)
        # IT: Dati delle nuvole cumulo (nuvole da bel tempo)
        clouds_data = [
            (450, SCREEN_HEIGHT - 350, 100, 24),   # Initial section
            (1000, SCREEN_HEIGHT - 380, 150, 24),  # Central section
            (1800, SCREEN_HEIGHT - 480, 120, 24),  # Advanced section
            (2650, SCREEN_HEIGHT - 420, 100, 24),  # Final section
            (3100, SCREEN_HEIGHT - 450, 80, 24),   # Final section
        ]
        
        # EN: Adds the grass ground extensions
        # IT: Aggiunge le estensioni del terreno erboso
        for x, y, width, height in ground_extensions_data:
            ground = Grass(x, y, width, height)
            self.platforms.append(ground)
        
        # EN: Adds all the platforms of the level
        # IT: Aggiunge tutte le piattaforme del livello
        for x, y, width, height, platform_type in platforms_data:
            platform = Platform(x, y, width, height, platform_type)
            self.platforms.append(platform)
        
        # EN: Adds all the cumulus clouds
        # IT: Aggiunge tutte le nuvole cumulo
        for x, y, width, height in clouds_data:
            cloud = ClearSky(x, y, width, height)
            self.platforms.append(cloud)
            
        # EN: Add the final flag
        # IT: Aggiungi la bandiera finale
        flag = GoalFlag(SCREEN_WIDTH * 4 + 200, SCREEN_HEIGHT - GROUND_HEIGHT - 100)
        self.platforms.append(flag)
    
    def get_platforms(self) -> List[Platform]:
        """EN: Returns all the platforms of the level"""
        """IT: Restituisce tutte le piattaforme del livello"""
        return [p for p in self.platforms if not p.is_destroyed()]
    
    def get_collision_rects(self) -> List[Rectangle]:
        """EN: Returns all collision rectangles of the active platforms"""
        """IT: Restituisce tutti i rettangoli di collisione delle piattaforme attive"""
        return [p.get_collision_rect() for p in self.get_platforms()]
    
    def check_platform_hit(self, x: int, y: int, player_mode: PlayerMode) -> Optional[str]:
        """EN: Checks if a platform has been hit from below"""
        """IT: Controlla se una piattaforma è stata colpita dal basso"""
        hit_rect = Rectangle(x - 16, y - 16, 32, 32)
        
        for platform in self.platforms:
            if platform.rect.collides_with(hit_rect):
                return platform.hit_from_below(player_mode)
        
        return None
    
    def get_spawn_position(self) -> Tuple[int, int]:
        """EN: Returns the player's spawn position"""
        """IT: Restituisce la posizione di spawn del giocatore"""
        return self.spawn_x, self.spawn_y
    
    def draw(self, renderer, camera_x: float = 0, graphics_mode: str = "very_low"):
        """EN: Draws all the platforms of the level"""
        """IT: Disegna tutte le piattaforme del livello"""
        platforms = self.get_platforms()
        
        # EN: First draw clouds (background layer)
        # IT: Prima disegna le nuvole (livello di sfondo)
        for platform in platforms:
            if platform.platform_type == "cloud":
                platform.draw(renderer, camera_x, graphics_mode)
        
        # EN: Then draw all other platforms (foreground layer)
        # IT: Poi disegna tutte le altre piattaforme (livello primo piano)
        for platform in platforms:
            if platform.platform_type != "cloud":
                platform.draw(renderer, camera_x, graphics_mode)
    
    def check_level_completion(self, player_x: int, player_y: int) -> bool:
        """EN: Checks if the player has reached the final flag"""
        """IT: Controlla se il giocatore ha raggiunto la bandierina finale"""
        for platform in self.platforms:
            if platform.platform_type == "flag":
                # EN: Checks if the player is near the flag (within 50 pixels)
                # IT: Controlla se il giocatore è vicino alla bandiera (entro 50 pixel)
                flag_rect = platform.get_collision_rect()
                if (abs(player_x - flag_rect.center_x) < 50 and 
                    abs(player_y - flag_rect.center_y) < 100):
                    return True
        return False
    
    def update(self):
        """EN: Updates the state of the level"""
        """IT: Aggiorna lo stato del livello"""
        # EN: Removes the destroyed platforms
        # IT: Rimuove le piattaforme distrutte
        self.platforms = [p for p in self.platforms if not p.is_destroyed()]
