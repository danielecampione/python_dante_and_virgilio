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

import math
from bird import Bird

class Swallow(Bird):
    def __init__(self, offset_x, offset_y, index):
        super().__init__(offset_x, offset_y)
        self.index = index

    def draw(self, draw_context, base_x, base_y, current_time, screen_width):
        """
        EN: Draw the swallow with flapping animation.
        IT: Disegna la rondine con animazione del battito d'ali.
        """
        bird_x = (base_x + self.offset_x) % (screen_width + 100) - 50
        
        # EN: Flapping animation
        # IT: Animazione battito ali
        wing_y = math.sin(current_time * 10 + self.index) * 5
        bird_y = base_y + self.offset_y + wing_y
        
        if 0 <= bird_x <= screen_width:
            # EN: Draw V shape
            # IT: Disegna forma a V
            draw_context.line([(bird_x - 5, bird_y - 2), (bird_x, bird_y), (bird_x + 5, bird_y - 2)], fill=(50, 50, 50), width=2)
