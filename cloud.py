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

from platform import Platform

"""
EN: Base Cloud class for Dante & Virgilio.
IT: Classe base Cloud per Dante & Virgilio.
"""
class Cloud(Platform):
    """
    EN: Base class for all cloud types
    IT: Classe base per tutti i tipi di nuvole
    """
    
    def __init__(self, x: int, y: int, width: int, height: int):
        """
        EN: Initialize a cloud
        IT: Inizializza una nuvola
        
        Args:
            x: X position
            y: Y position  
            width: Cloud width
            height: Cloud height
        """
        # EN: Clouds use "cloud" platform type
        # IT: Le nuvole usano il tipo piattaforma "cloud"
        super().__init__(x, y, width, height, "cloud")
