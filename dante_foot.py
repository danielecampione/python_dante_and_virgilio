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

from foot import Foot
from constants import BROWN

"""
EN: DanteFoot class for Dante & Virgilio
IT: Classe DanteFoot per Dante & Virgilio
"""
class DanteFoot(Foot):
    """
    EN: Class for Dante's foot
    IT: Classe per il piede di Dante
    """
    
    def __init__(self):
        """
        EN: Initialize Dante's foot
        IT: Inizializza il piede di Dante
        """
        super().__init__()
        self.width = 8
        self.height = 4
        self.color = BROWN
    
    def draw(self, renderer, x: int, y: int):
        """
        EN: Draw Dante's foot
        IT: Disegna il piede di Dante
        """
        renderer.draw_rectangle(x, y, self.width, self.height, self.color)
