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

from cloud import Cloud

"""
EN: Cumulus cloud class for Dante & Virgilio
Fair-weather cumulus clouds (Cumulus humilis)
IT: Classe nuvola Cumulo per Dante & Virgilio
Nuvole cumulo da bel tempo (Cumulus humilis)
"""
class Cumulus(Cloud):
    """
    EN: Cumulus cloud - Fair-weather cumulus (Cumulus humilis)
    Small, white, fluffy clouds that appear in fair weather
    IT: Nuvola Cumulo - Cumulo da bel tempo (Cumulus humilis)
    Piccole nuvole bianche e soffici che appaiono con bel tempo
    """
    
    def __init__(self, x: int, y: int, width: int = 100, height: int = 24):
        """
        EN: Initialize a cumulus cloud
        IT: Inizializza una nuvola cumulo
        
        Args:
            x: X position
            y: Y position
            width: Cloud width (default: 100px for fair-weather cumulus)
            height: Cloud height (default: 24px for fair-weather cumulus)
        """
        super().__init__(x, y, width, height)
