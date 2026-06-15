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

import random
import math
from typing import List, Tuple, Optional

"""
EN: Particle system for Dante & Virgilio.
IT: Sistema particellare per Dante & Virgilio.
"""
class Particle:
    """
    EN: Represents a single particle
    IT: Rappresenta una singola particella
    """
    def __init__(self, x: float, y: float, 
                 vel_x: float, vel_y: float, 
                 color: Tuple[int, int, int], 
                 life: int, size: float, 
                 gravity: float = 0.0,
                 decay: float = 0.0):
        self.x = x
        self.y = y
        self.vel_x = vel_x
        self.vel_y = vel_y
        self.color = color
        self.life = life
        self.max_life = life
        self.size = size
        self.gravity = gravity
        self.decay = decay  # EN: Size reduction per frame
                            # IT: Riduzione dimensione per frame

    def update(self) -> bool:
        """
        EN: Updates the particle. Returns False if dead.
        IT: Aggiorna la particella. Restituisce False se svanita.
        """
        self.x += self.vel_x
        self.y += self.vel_y
        self.vel_y += self.gravity
        self.life -= 1
        
        if self.decay > 0:
            self.size -= self.decay
            if self.size < 0:
                self.size = 0
                return False
                
        return self.life > 0

class ParticleSystem:
    """
    EN: Manages all particles
    IT: Gestisce tutte le particelle
    """
    def __init__(self):
        self.particles: List[Particle] = []

    def add_particle(self, particle: Particle):
        self.particles.append(particle)

    def create_dust_puff(self, x: int, y: int, count: int = 5, color: Tuple[int, int, int] = (200, 200, 200)):
        """
        EN: Creates a dust puff (e.g., landing, running)
        IT: Crea uno sbuffo di polvere (es. atterraggio, corsa)
        """
        for _ in range(count):
            angle = random.uniform(math.pi, 2 * math.pi)  # EN: Upwards arc
                                                          # IT: Arco verso l'alto
            speed = random.uniform(0.5, 2.0)
            vel_x = math.cos(angle) * speed
            vel_y = math.sin(angle) * speed
            life = random.randint(10, 20)
            size = random.uniform(2, 4)
            
            self.add_particle(Particle(
                x, y, vel_x, vel_y, color, life, size, gravity=0.1, decay=0.1
            ))

    def create_brick_debris(self, x: int, y: int, color: Tuple[int, int, int]):
        """
        EN: Creates debris from a broken brick
        IT: Crea detriti da un mattone rotto
        """
        for _ in range(4):  # EN: 4 main chunks
                            # IT: 4 blocchi principali
            vel_x = random.uniform(-4, 4)
            vel_y = random.uniform(-8, -4)
            life = 60
            size = random.uniform(6, 10)
            
            self.add_particle(Particle(
                x, y, vel_x, vel_y, color, life, size, gravity=0.5
            ))

    def update(self):
        """
        EN: Update all particles
        IT: Aggiorna tutte le particelle
        """
        # EN: Keep only alive particles
        # IT: Mantieni solo le particelle ancora attive
        self.particles = [p for p in self.particles if p.update()]

    def draw(self, renderer, camera_x: float):
        """
        EN: Draw all particles
        IT: Disegna tutte le particelle
        """
        for p in self.particles:
            screen_x = int(p.x - camera_x)
            screen_y = int(p.y)
            
            # EN: Simple check if on screen
            # IT: Controllo semplice per verificare se è sullo schermo
            if 0 <= screen_x <= renderer.width and 0 <= screen_y <= renderer.height:
                renderer.draw_particle(screen_x, screen_y, p.size, p.color)
