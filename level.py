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
from grass import Grass

"""
EN: Level class for Dante & Virgilio.
IT: Classe Level per Dante & Virgilio.
"""
class Level:
    """
    EN: Class to manage a complete level.
    IT: Classe per gestire un livello completo.
    """
    
    def __init__(self, level_number: int = 1):
        self.level_number = level_number
        self.platforms: List[Platform] = []
        self.spawn_x = 100
        self.spawn_y = SCREEN_HEIGHT - 200
        
        # EN: Creates the level
        # IT: Crea il livello
        self._create_level()
    
    def _create_level(self):
        """
        EN: Creates the platforms of the level.
        IT: Crea le piattaforme del livello.
        """
        # EN: Base grass ground
        # IT: Terreno erboso di base
        ground = Grass(0, SCREEN_HEIGHT - GROUND_HEIGHT, 
                      SCREEN_WIDTH, GROUND_HEIGHT)
        self.platforms.append(ground)
