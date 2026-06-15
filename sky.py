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
EN: Base Sky class for Dante & Virgilio.
IT: Classe base Sky per Dante & Virgilio.
"""
class Sky(Platform):
    """
    EN: Base class for all sky objects (clouds)
    IT: Classe base per tutti gli oggetti del cielo (nuvole)
    """
    
    def __init__(self, x: int, y: int, width: int, height: int):
        """
        EN: Initialize a sky object
        IT: Inizializza un oggetto del cielo
        
        Args:
            x: X position
            y: Y position  
            width: Object width
            height: Object height
        """
        # EN: Sky objects use "cloud" platform type for rendering
        # IT: Gli oggetti del cielo usano il tipo piattaforma "cloud" per il rendering
        super().__init__(x, y, width, height, "cloud")
