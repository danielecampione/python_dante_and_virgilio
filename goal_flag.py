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

"""
EN: Class for the level end goal flag.
IT: Classe per la bandiera di fine livello.
"""

from flag import Flag

class GoalFlag(Flag):
    
    def __init__(self, x: int, y: int):
        """
        EN: Initialize the goal flag
        IT: Inizializza la bandiera di fine livello
        
        Args:
            x: X position
            y: Y position
        """
        # EN: Standard size for the goal flag
        # IT: Dimensioni standard per la bandiera di fine livello
        super().__init__(x, y, 20, 100)
