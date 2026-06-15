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
EN: Grass ground class for Dante & Virgilio.
Grassy terrain/ground surface.
IT: Classe terreno erboso per Dante & Virgilio.
Superficie di terreno erboso.
"""
class Grass(Platform):
    """
    EN: Grass ground - Grassy terrain surface
    The basic ground surface covered with grass
    IT: Terreno erboso - Superficie di terreno erboso
    La superficie di terreno base ricoperta d'erba
    """
    
    def __init__(self, x: int, y: int, width: int, height: int):
        """
        EN: Initialize a grass ground surface
        IT: Inizializza una superficie di terreno erboso
        
        Args:
            x: X position
            y: Y position
            width: Ground width
            height: Ground height
        """
        # EN: Grass ground uses "ground" platform type
        # IT: Il terreno erboso usa il tipo piattaforma "ground"
        super().__init__(x, y, width, height, "ground")
