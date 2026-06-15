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
EN: Base Flag class for Dante & Virgilio
IT: Classe base Flag per Dante & Virgilio
"""
class Flag(Platform):
    """
    EN: Base class for all flags
    IT: Classe base per tutte le bandiere
    """
    
    def __init__(self, x: int, y: int, width: int = 20, height: int = 100):
        """
        EN: Initialize a flag
        IT: Inizializza una bandiera
        
        Args:
            x: X position
            y: Y position
            width: Flag width
            height: Flag height
        """
        # EN: Flags use "flag" platform type
        # IT: Le bandiere usano il tipo piattaforma "flag"
        super().__init__(x, y, width, height, "flag")
