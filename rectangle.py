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
EN: Rectangle class for Dante & Virgilio.
IT: Classe Rectangle per Dante & Virgilio.
"""

class Rectangle:
    """EN: Class to represent a rectangle (replacement for pygame.Rect)"""
    """IT: Classe per rappresentare un rettangolo (sostituto di pygame.Rect)"""
    
    def __init__(self, x: int, y: int, width: int, height: int):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
    
    @property
    def left(self) -> int:
        return self.x
    
    @property
    def right(self) -> int:
        return self.x + self.width
    
    @property
    def top(self) -> int:
        return self.y
    
    @property
    def bottom(self) -> int:
        return self.y + self.height
    
    @property
    def center_x(self) -> int:
        return self.x + self.width // 2
    
    @property
    def center_y(self) -> int:
        return self.y + self.height // 2
    
    def collides_with(self, other: 'Rectangle') -> bool:
        """EN: Checks if this rectangle collides with another"""
        """IT: Controlla se questo rettangolo collide con un altro"""
        return (self.left < other.right and
                self.right > other.left and
                self.top < other.bottom and
                self.bottom > other.top)
    
    def contains_point(self, x: int, y: int) -> bool:
        """EN: Checks if a point is contained within the rectangle"""
        """IT: Controlla se un punto è contenuto nel rettangolo"""
        return (self.left <= x <= self.right and
                self.top <= y <= self.bottom)
    
    def __repr__(self) -> str:
        return f"Rectangle({self.x}, {self.y}, {self.width}, {self.height})"
