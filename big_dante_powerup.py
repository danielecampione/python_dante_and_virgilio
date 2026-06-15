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

from powerup import PowerUp

"""
EN: BigDantePowerUp class.
IT: Classe BigDantePowerUp.
"""
class BigDantePowerUp(PowerUp):
    """EN: PowerUp that makes Dante big (Green Mushroom)"""
    """IT: PowerUp che rende Dante grande (Fungo Verde)"""
    
    def __init__(self, x: int, y: int, direction: int = -1):
        super().__init__(x, y, "green_mushroom", direction)
