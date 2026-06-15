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

import time
from swallow import Swallow

class Flock:
    def __init__(self, screen_width):
        self.screen_width = screen_width
        self.birds = []
        self._create_flock()

    def _create_flock(self):
        """
        EN: Create a flock of swallows in V-formation.
        IT: Crea uno stormo di rondini in formazione a V.
        """
        num_birds = 5
        for i in range(num_birds):
            # EN: V-formation offsets
            # IT: Offset per formazione a V
            offset_x = i * 20
            offset_y = abs(i - num_birds // 2) * 10
            self.birds.append(Swallow(offset_x, offset_y, i))

    def draw(self, draw_context):
        """
        EN: Draw the entire flock.
        IT: Disegna l'intero stormo.
        """
        current_time = time.time()
        
        # EN: Move birds across the screen over time
        # IT: Muovi gli uccelli attraverso lo schermo nel tempo
        base_x = (current_time * 50) % (self.screen_width + 200) - 100
        base_y = 150
        
        for bird in self.birds:
            bird.draw(draw_context, base_x, base_y, current_time, self.screen_width)
