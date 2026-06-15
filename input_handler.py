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
EN:
InputHandler class for Dante & Virgilio.
Handles keyboard controls with Tkinter.

IT:
Classe InputHandler per Dante & Virgilio.
Gestisce i controlli da tastiera con Tkinter.
"""


import tkinter as tk
from typing import Dict, Set, Callable, Optional
from constants import *

class InputHandler:
    """
    EN: Class to handle keyboard input.
    IT: Classe per gestire l'input da tastiera.
    """
   
    def __init__(self):
        # EN: State of pressed keys
        # IT: Stato dei tasti premuti
        self.pressed_keys: Set[str] = set()
        self.key_callbacks: Dict[str, Callable] = {}
        
        # EN: Key mapping
        # IT: Mappatura dei tasti
        self.key_mapping = {
            'Left': KEY_LEFT,
            'Right': KEY_RIGHT,
            'Up': KEY_UP,
            'Down': KEY_DOWN,
            'Control_L': KEY_CTRL,
            'Control_R': KEY_CTRL,
            'space': KEY_SPACE,
            'Escape': KEY_ESC,
            'r': 'r'  # EN: R key for debug info toggle
                      # IT: Tasto R per attivare/disattivare info debug
        }
        
        # EN: Special state for control keys
        # IT: Stato speciale per i tasti di controllo
        self.ctrl_pressed = False
        self.running = False
    
    def handle_key_press(self, event):
        """
        EN: Handles a key press
        IT: Gestisce la pressione di un tasto
        """
        key_name = event.keysym
        
        # EN: Map the key to our system
        # IT: Mappa il tasto al nostro sistema
        if key_name in self.key_mapping:
            mapped_key = self.key_mapping[key_name]
            self.pressed_keys.add(mapped_key)
            
            # EN: Special handling for CTRL
            # IT: Gestione speciale per CTRL
            if mapped_key == KEY_CTRL:
                self.ctrl_pressed = True
                self.running = True
            
            # EN: Call callback if present
            # IT: Chiama callback se presente
            if mapped_key in self.key_callbacks:
                self.key_callbacks[mapped_key](True)
    
    def handle_key_release(self, event):
        """
        EN: Handles a key release
        IT: Gestisce il rilascio di un tasto
        """
        key_name = event.keysym
        
        # EN: Map the key to our system
        # IT: Mappa il tasto al nostro sistema
        if key_name in self.key_mapping:
            mapped_key = self.key_mapping[key_name]
            self.pressed_keys.discard(mapped_key)
            
            # EN: Special handling for CTRL
            # IT: Gestione speciale per CTRL
            if mapped_key == KEY_CTRL:
                self.ctrl_pressed = False
                self.running = False
            
            # EN: Call callback if present
            # IT: Chiama callback se presente
            if mapped_key in self.key_callbacks:
                self.key_callbacks[mapped_key](False)
    
    def is_key_pressed(self, key: str) -> bool:
        """
        EN: Checks if a key is pressed
        IT: Controlla se un tasto è premuto
        """
        return key in self.pressed_keys
    
    def is_running(self) -> bool:
        """
        EN: Checks if the CTRL key is pressed (run mode)
        IT: Controlla se il tasto CTRL è premuto (modalità corsa)
        """
        return self.ctrl_pressed
    
    def is_moving_left(self) -> bool:
        """
        EN: Checks if moving left
        IT: Controlla se si sta muovendo a sinistra
        """
        return self.is_key_pressed(KEY_LEFT)
    
    def is_moving_right(self) -> bool:
        """
        EN: Checks if moving right
        IT: Controlla se si sta muovendo a destra
        """
        return self.is_key_pressed(KEY_RIGHT)
    
    def is_jumping(self) -> bool:
        """
        EN: Checks if jumping
        IT: Controlla se si sta saltando
        """
        return self.is_key_pressed(KEY_UP)
    
    def is_crouching(self) -> bool:
        """
        EN: Checks if crouching
        IT: Controlla se si sta accovacciando
        """
        return self.is_key_pressed(KEY_DOWN)
    
    def is_firing(self) -> bool:
        """
        EN: Checks if shooting
        IT: Controlla se si sta sparando
        """
        return self.is_key_pressed(KEY_SPACE)
    
    def is_escaping(self) -> bool:
        """
        EN: Checks if exit is requested
        IT: Controlla se si vuole uscire
        """
        return self.is_key_pressed(KEY_ESC)
    
    def get_movement_direction(self) -> Optional[Direction]:
        """
        EN: Returns the movement direction
        IT: Restituisce la direzione del movimento
        """
        if self.is_moving_left() and not self.is_moving_right():
            return Direction.LEFT
        elif self.is_moving_right() and not self.is_moving_left():
            return Direction.RIGHT
        return None
    
    def get_movement_speed(self) -> int:
        """
        EN: Returns the movement speed based on pressed keys
        IT: Restituisce la velocità di movimento basata sui tasti premuti
        """
        if self.is_running():
            return PLAYER_RUN_SPEED
        return PLAYER_SPEED
    
    def register_key_callback(self, key: str, callback: Callable[[bool], None]):
        """
        EN: Registers a callback for a specific key
        IT: Registra una callback per un tasto specifico
        """
        self.key_callbacks[key] = callback
    
    def unregister_key_callback(self, key: str):
        """
        EN: Removes a callback for a specific key
        IT: Rimuove una callback per un tasto specifico
        """
        if key in self.key_callbacks:
            del self.key_callbacks[key]
    
    def clear_all_keys(self):
        """
        EN: Clears all pressed keys
        IT: Pulisce tutti i tasti premuti
        """
        self.pressed_keys.clear()
        self.ctrl_pressed = False
        self.running = False
    
    def get_pressed_keys(self) -> Set[str]:
        """
        EN: Returns the set of pressed keys
        IT: Restituisce l'insieme dei tasti premuti
        """
        return self.pressed_keys.copy()
    
    def bind_to_widget(self, widget):
        """
        EN: Connects the input handler to a Tkinter widget
        IT: Collega l'input handler a un widget Tkinter
        """
        widget.bind('<KeyPress>', self.handle_key_press)
        widget.bind('<KeyRelease>', self.handle_key_release)
        widget.focus_set()  # EN: Ensure that the widget can receive keyboard events
                            # IT: Assicura che il widget possa ricevere eventi da tastiera

    
    def get_input_state(self) -> Dict[str, bool]:
        """
        EN: Returns the complete input state for debugging
        IT: Restituisce lo stato completo dell'input per debug
        """
        return {
            'left': self.is_moving_left(),
            'right': self.is_moving_right(),
            'up': self.is_jumping(),
            'down': self.is_crouching(),
            'ctrl': self.is_running(),
            'space': self.is_firing(),
            'escape': self.is_escaping(),
            'direction': self.get_movement_direction(),
            'speed': self.get_movement_speed()
        }