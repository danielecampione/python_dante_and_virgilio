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
EN: FireDantePowerUp class
IT: Classe FireDantePowerUp
"""
class FireDantePowerUp(PowerUp):
    """EN: PowerUp that makes Dante fire (Fire Flower)"""
    """IT: PowerUp che rende Dante fuoco (Fiore di Fuoco)"""
    
    def __init__(self, x: int, y: int, direction: int = -1):
        super().__init__(x, y, "fire_flower", direction)
