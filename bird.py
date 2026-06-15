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
EN: The Bird class.
IT: La classe Bird.
"""
class Bird:
    def __init__(self, offset_x, offset_y):
        self.offset_x = offset_x
        self.offset_y = offset_y

    def draw(self, draw_context, base_x, base_y, current_time, screen_width):
        """
        EN: Draw the bird. Must be implemented by subclasses.
        IT: Disegna l'uccello. Deve essere implementato dalle sottoclassi.
        """
        raise NotImplementedError("Subclasses must implement draw method")
