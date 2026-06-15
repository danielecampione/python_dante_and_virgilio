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

import time
import sys
from typing import Optional
from constants import *
from renderer import Renderer
from input_handler import InputHandler
from player import Player
from enemy import Enemy
from platform import Platform
from level1 import Level1
from main_menu import MainMenu
from graphics_options_menu import GraphicsOptionsMenu
from i18n import i18n, _
from particle import ParticleSystem

"""
EN:
Main Game class for Dante & Virgilio.
Manages the main loop and coordinates all game components.

IT:
Classe Game principale per Dante & Virgilio.
Gestisce il ciclo principale e coordina tutti i componenti del gioco.
"""
class Game:
    """
    EN: Main class of the game Dante & Virgilio
    IT: Classe principale del gioco Dante & Virgilio
    """
    
    def __init__(self, root):
        # EN: Save the reference to the main window
        # IT: Salva il riferimento alla finestra principale
        self.root = root
        self.root.title("Dante & Virgilio")
        self.root.geometry(f"{SCREEN_WIDTH}x{SCREEN_HEIGHT}")
        self.root.resizable(False, False)
        
        # EN: Initialize the main components
        # IT: Inizializza i componenti principali
        self.renderer = Renderer(SCREEN_WIDTH, SCREEN_HEIGHT, root)
        self.renderer.game_instance = self  # EN: Reference to access graphic options
                                            # IT: Riferimento per accedere alle opzioni grafiche
        self.input_handler = InputHandler()
        
        # EN: Graphic options
        # IT: Opzioni grafiche
        self.graphics_mode = "very_low"  # EN: "very_low" (vector) or "high" (images)
                                         # IT: "very_low" (vettoriale) o "high" (immagini)
        self.show_graphics_menu = False
        self.loaded_images = {}  # EN: Cache for images
                                 # IT: Cache per le immagini
        
        # EN: Particle System
        # IT: Sistema particellare
        self.particle_system = ParticleSystem()
        
        # EN: Debug info display control (hidden by default, activated with R key)
        # IT: Controllo visualizzazione info debug (nascoste di default, attivate con tasto R)
        self.show_debug_info = False
        
        # EN: Game state
        # IT: Stato del gioco
        self.running = True
        self.paused = False
        self.game_state = "MENU"  # EN: Start from the menu
                                  # IT: Inizia dal menu
        self.level_completed = False
        
        # EN: Menu system
        # IT: Sistema di menu
        self.main_menu = MainMenu(self.renderer.canvas, self.renderer.root, self)
        self.graphics_options_menu = GraphicsOptionsMenu(self.renderer.canvas, self.renderer.root, self)
        
        # EN: Load graphic preferences
        # IT: Carica le preferenze grafiche
        self.graphics_options_menu.load_graphics_preference()
        
        # EN: Initialize player and level as None (they will be created when the game starts)
        # IT: Inizializza giocatore e livello come None (verranno creati quando si avvia il gioco)
        self.player = None
        self.level = None
        self.enemies = []
        
        # EN: Frame rate control
        # IT: Controllo del frame rate
        self.clock_last_time = time.time()
        self.frame_time = 1.0 / FPS
        
        # EN: Game statistics
        # IT: Statistiche di gioco
        self.time_left = 400  # EN: Level time
                              # IT: Tempo del livello
        self.time_timer = 0
        
        # EN: Camera scrolling
        # IT: Scorrimento della telecamera
        self.camera_x = 0
        
        # EN: Connect input events
        # IT: Collega gli eventi di input
        self._setup_input()
        
        print("Dante & Virgilio ( Python Version ) initialized")
        print("Menu system activated")
        
        # EN: Show the main menu at startup
        # IT: Mostra il menu principale all'avvio
        self.show_main_menu()

    def game_loop(self):
        """
        EN: The main game loop.
        IT: Il loop principale del gioco.
        """
        if not self.running:
            self._cleanup()
            return

        self.handle_events()
        self.update()
        self.draw()

        # EN: Maintains the frame rate
        # IT: Mantiene la frequenza dei fotogrammi
        self.root.after(int(self.frame_time * 1000), self.game_loop)
    
    def draw_gradient_background(self):
        """
        EN: Draw a gradient background for the menu
        IT: Disegna uno sfondo sfumato per il menu
        """
        # EN: Gradient background from dark blue to black
        # IT: Sfondo sfumato dal blu scuro al nero
        for i in range(600):
            color_value = int(20 - (i / 600) * 20)
            color = f"#{color_value:02x}{color_value:02x}{min(40, color_value + 20):02x}"
            self.renderer.canvas.create_line(0, i, 800, i, fill=color, width=1)
    
    def _setup_input(self):
        """
        EN: Configure input handling
        IT: Configura la gestione dell'input
        """
        # EN: Connect the input handler to the renderer
        # IT: Collega l'input handler al renderer
        self.input_handler.bind_to_widget(self.renderer.root)
        
        # EN: Register callback for special keys
        # IT: Registra callback per tasti speciali
        self.input_handler.register_key_callback(KEY_ESC, self._handle_escape)
        # EN: Register R key callback to toggle debug info display
        # IT: Registra callback per tasto R per attivare/disattivare visualizzazione info debug
        self.input_handler.register_key_callback('r', self._handle_debug_toggle)
    
    def _handle_escape(self, pressed: bool):
        """
        EN: Handles the ESC key
        IT: Gestisce il tasto ESC
        """
        if pressed:
            if self.game_state == "PLAYING":
                if self.level_completed:
                    self.restart()
                    self.show_main_menu()
                    return
                else:
                    self.game_state = "GAME_OVER"
            elif self.game_state == "GAME_OVER":
                self.restart()
                # EN: Return to the main menu instead of restarting
                # IT: Torna al menu principale invece di riavviare
                self.show_main_menu()
                return
            # EN: In the main menu, ESC does nothing (it does not close the app)
            # IT: Nel menu principale, ESC non fa nulla (non chiude l'app)
    
    def _handle_debug_toggle(self, pressed: bool):
        """
        EN: Handles R key to toggle debug info display
        IT: Gestisce il tasto R per attivare/disattivare la visualizzazione delle info debug
        """
        if pressed and self.game_state == "PLAYING":
            self.show_debug_info = not self.show_debug_info
    
    def load_image(self, filename, size=None):
        """
        EN: Upload an image from the img folder
        IT: Carica un'immagine dalla cartella img
        """
        if not PIL_AVAILABLE:
            return None
            
        cache_key = f"{filename}_{size}"
        if cache_key in self.loaded_images:
            return self.loaded_images[cache_key]
            
        try:
            import os
            img_path = os.path.join(os.path.dirname(__file__), "img", filename)
            if os.path.exists(img_path):
                image = Image.open(img_path)
                if size:
                    image = image.resize(size, Image.Resampling.LANCZOS if hasattr(Image, 'Resampling') else Image.LANCZOS)
                photo = ImageTk.PhotoImage(image)
                self.loaded_images[cache_key] = photo
                return photo
        except Exception as e:
            print(f"Errore nel caricamento dell'immagine {filename}: {e}")
        return None
    
    def handle_events(self):
        """
        EN: Handles the game events
        IT: Gestisce gli eventi del gioco
        """
        # EN: Check if the window is still open
        # IT: Controlla se la finestra è ancora aperta
        if not self.renderer.handle_events():
            self.running = False
            return
        
        # EN: Handles special input only during gameplay
        # IT: Gestisce input speciali solo durante il gioco
        if self.game_state == "PLAYING":
            if self.input_handler.is_escaping():
                self.show_main_menu()
        elif self.game_state == "MENU":
            # EN: In the main menu, ESC does nothing (it does not close the app)
            # IT: Nel menu principale, ESC non fa nulla (non chiude l'app)
            pass
    
    def update(self):
        """
        EN: Update the game logic
        IT: Aggiorna la logica del gioco
        """
        # EN: Update only if we are in game mode
        # IT: Aggiorna solo se siamo in modalità gioco
        if self.game_state != "PLAYING" or self.paused:
            return
        
        # EN: If we don't have a player or a level, do not update
        # IT: Se non abbiamo giocatore o livello, non aggiorniamo
        if not self.player or not self.level:
            return
        
        # EN: If we are in game over, do not update the game logic
        # IT: Se siamo in game over, non aggiorniamo la logica di gioco
        if self.game_state == "GAME_OVER":
            return
            
        # EN: Update the level timer
        # IT: Aggiorna il timer del livello
        self.time_timer += 1
        if self.time_timer >= FPS:  # EN: Every second
                                    # IT: Ogni secondo
            self.time_left -= 1
            self.time_timer = 0
            
            # EN: If the time runs out
            # IT: Se il tempo finisce
            if self.time_left <= 0:
                self.player.take_damage()
                self.time_left = 400
        
        # EN: Update the player
        # IT: Aggiorna il giocatore
        self.player.handle_input(self.input_handler)
        self.player.update(self.level.get_platforms())
        
        # EN: Update the camera to follow the player
        # IT: Aggiorna la camera per seguire il giocatore
        self._update_camera()
        
        # EN: Update the level
        # IT: Aggiorna il livello
        self.level.update()
        
        # EN: Update the enemies
        # IT: Aggiorna i nemici
        for enemy in self.enemies:
            enemy.update(self.level.get_platforms())
        
        # EN: Remove inactive enemies
        # IT: Rimuovi nemici inattivi
        self.enemies = [enemy for enemy in self.enemies if enemy.active]
        
        # EN: Check collisions with enemies
        # IT: Controlla collisioni con i nemici
        self._check_enemy_collisions()
        
        # EN: Check collisions between fireballs and enemies
        # IT: Controlla collisioni tra palle di fuoco e nemici
        self._check_fireball_enemy_collisions()
        
        # EN: Check game over conditions
        # IT: Controlla condizioni di fine gioco
        self._check_game_conditions()
        
        # EN: Update particles
        # IT: Aggiorna particelle
        self.particle_system.update()
    
    def _update_camera(self):
        """
        EN: Update the camera position to follow the player
        IT: Aggiorna la posizione della camera per seguire il giocatore
        """
        # EN: The camera follows the player, keeping them at the center of the screen
        # IT: La camera segue il giocatore mantenendolo al centro dello schermo
        target_camera_x = self.player.x - SCREEN_WIDTH // 2
        
        # EN: Do not allow the camera to move left of the level start
        # IT: Non permettere alla camera di andare a sinistra dell'inizio del livello
        if target_camera_x < 0:
            target_camera_x = 0
        
        # EN: Smooth camera movement (optional)
        # IT: Smooth camera movement (opzionale)
        self.camera_x = target_camera_x
    
    def _check_enemy_collisions(self):
        """
        EN: Check collisions between the player and enemies
        IT: Controlla le collisioni tra il giocatore e i nemici
        """
        if not self.player:
            return
            
        player_rect = self.player.get_rect()
        
        for enemy in self.enemies[:]:
            if not enemy.active:
                continue
                
            enemy_rect = enemy.get_rect()
            
            if player_rect.collides_with(enemy_rect):
                # EN: Check if the player is jumping on the enemy
                # IT: Controlla se il giocatore sta saltando sul nemico
                if (self.player.vel_y > 0 and 
                    self.player.y < enemy.y and 
                    abs(self.player.x + self.player.width/2 - enemy.x - enemy.width/2) < enemy.width/2 + 5):
                    # EN: The player kills the enemy by jumping on it
                    # IT: Il giocatore uccide il nemico saltandoci sopra
                    enemy.active = False
                    self.player.vel_y = -8  # EN: Small bounce
                                            # IT: Piccolo rimbalzo
                    self.player.score += 100  # EN: Points for killing the enemy
                                              # IT: Punti per aver ucciso il nemico
                else:
                    # EN: Side collision - the player takes damage
                    # IT: Collisione laterale - il giocatore subisce danno
                    if not self.player.invincible:
                        self.player.take_damage()
    
    def _check_fireball_enemy_collisions(self):
        """
        EN: Check collisions between fireballs and enemies
        IT: Controlla le collisioni tra le palle di fuoco e i nemici
        """
        if not self.player:
            return
            
        fireballs = self.player.get_fireballs()
        
        for fireball in fireballs[:]:
            if not fireball.active:
                continue
                
            fireball_rect = fireball.get_rect()
            
            for enemy in self.enemies[:]:
                if not enemy.active:
                    continue
                    
                enemy_rect = enemy.get_rect()
                
                if fireball_rect.collides_with(enemy_rect):
                    # EN: The fireball kills the enemy
                    # IT: La palla di fuoco uccide il nemico
                    enemy.active = False
                    fireball.active = False
                    # EN: Add points for killing the enemy with the fireball
                    # IT: Aggiungi punti per aver ucciso il nemico con la palla di fuoco
                    self.player.score += 200
                    break  # EN: Exit the enemy loop for this fireball
                           # IT: Esci dal loop dei nemici per questa palla di fuoco
    
    def _create_enemies(self):
        """
        EN: Creates enemies for the current level
        IT: Crea i nemici per il livello corrente
        """
        self.enemies.clear()
        
        # EN: First enemy - positioned near the player to be visible from the start
        # IT: Primo nemico - posizionato vicino al giocatore per renderlo visibile dall'inizio
        # EN: We place it at x=500 so it is visible in the first screen
        # IT: Lo mettiamo a x=500 così è visibile nella prima schermata
        enemy_x = 500
        enemy_y = SCREEN_HEIGHT - GROUND_HEIGHT - ENEMY_HEIGHT - 5  # EN: Above the ground
                                                                    # IT: Sopra il terreno
        
        # EN: Create an ochre enemy that walks back and forth
        # IT: Crea un nemico ocra che cammina avanti e indietro
        enemy = Enemy(enemy_x, enemy_y, direction=-1)  # EN: It moves to the left
                                                       # IT: Si muove verso sinistra
        self.enemies.append(enemy)
        
        # EN: Second enemy - positioned on a rigid platform further in the level
        # IT: Secondo nemico - posizionato su una piattaforma rigida più avanti nel livello
        enemy2_x = 2300
        enemy2_y = SCREEN_HEIGHT - 320 - ENEMY_HEIGHT - 5  # EN: Above the solid platform
                                                           # IT: Sopra la piattaforma rigida
        
        # EN: Create a second ochre enemy
        # IT: Crea un secondo nemico ocra
        enemy2 = Enemy(enemy2_x, enemy2_y, direction=1)  # Si muove verso destra
        self.enemies.append(enemy2)
        
        # EN: Third enemy - positioned right after the first pipe (x=600) to have 3 enemies total (the three beasts)
        # IT: Terzo nemico - posizionato subito dopo il secondo tubo (x=1180) per avere 3 nemici in totale (le tre fiere)
        enemy3_x = 1244  # Subito dopo il secondo tubo che finisce
        enemy3_y = SCREEN_HEIGHT - GROUND_HEIGHT - ENEMY_HEIGHT - 5  # EN: Above the ground
                                                                     # IT: Sopra il terreno

        # EN: Create a third ochre enemy
        # IT: Crea un terzo nemico ocra
        enemy3 = Enemy(enemy3_x, enemy3_y, direction=-1)  # EN: It moves to the left
                                                          # IT: Si muove verso sinistra
        self.enemies.append(enemy3)

    def _check_game_conditions(self):
        """
        EN: Check the win/lose conditions
        IT: Controlla le condizioni di vittoria/sconfitta
        """
        if not self.player:
            return
            
        # EN: Game Over if there are no more lives
        # IT: Game Over se non ci sono più vite
        if self.player.lives <= 0:
            self.game_state = "GAME_OVER"
        
        # EN: Check if the player has completed the level
        # IT: Controlla se il giocatore ha completato il livello
        if self.level and self.level.check_level_completion(self.player.x, self.player.y):
            self.level_completed = True

    def draw(self):
        """
        EN: Draw all the game elements
        IT: Disegna tutti gli elementi del gioco
        """
        if self.game_state == "MENU":
            return

        if self.game_state == "PLAYING":
            if self.level_completed:
                self._draw_victory_screen()
            elif not self.player or not self.level:
                self.show_main_menu()
                return
            else:
                self._draw_game()
        elif self.game_state == "GAME_OVER":
            self._draw_game_over_screen()

        self.renderer.update_display()
    
    def _draw_ui(self):
        """
        EN: Draws the user interface
        IT: Disegna l'interfaccia utente
        """
        # EN: Only show debug info if enabled with R key
        # IT: Mostra le info debug solo se abilitate con il tasto R
        if self.show_debug_info:
            stats = self.player.get_stats()
            
            # EN: Main information
            # IT: Informazioni principali
            ui_texts = [
                f"DANTE: {stats['score']:06d}",
                f"COINS: {stats['coins']:02d}",
                f"WORLD: 1-1",
                f"TIME: {self.time_left:03d}",
                f"LIVES: {stats['lives']}"
            ]
            
            # EN: Draw the information at the top
            # IT: Disegna le informazioni in alto
            y_offset = 10
            for i, text in enumerate(ui_texts):
                x_pos = 10 + (i * 120)
                if x_pos < SCREEN_WIDTH - 100:
                    self.renderer.draw_text(text, x_pos, y_offset, BLACK)
            
            # EN: Player status
            # IT: Stato del giocatore
            mode_text = f"Modalità: {stats['mode']}"
            self.renderer.draw_text(mode_text, SCREEN_WIDTH - 150, 10, BLACK)
            
            # EN: Draw debug info
            # IT: Disegna informazioni di debug
            self._draw_debug_info()
    
    def _draw_debug_info(self):
        """
        EN: Draw debug information
        IT: Disegna informazioni di debug
        """
        stats = self.player.get_stats()
        debug_text = f"Pos: ({stats['position'][0]}, {stats['position'][1]}) | Stato: {stats['state']}"
        self.renderer.draw_text(debug_text, 10, 40, BLACK, 'small')
        
        # EN: Information about the active controls
        # IT: Informazioni sui controlli attivi
        input_state = self.input_handler.get_input_state()
        active_keys = [key for key, active in input_state.items() if active and isinstance(active, bool)]
        if active_keys:
            keys_text = f"Tasti: {', '.join(active_keys)}"
            self.renderer.draw_text(keys_text, 10, 60, BLACK, 'small')
    
    def _draw_instructions(self):
        """
        EN: Draws control instructions
        IT: Disegna le istruzioni di controllo
        """
        instructions = [
            "Controlli:",
            "← → : Movimento",
            "↑ : Salto",
            "Ctrl : Corsa",
            "Spazio : Fuoco",
            "R : Mostra/Nascondi pannello info",
            "G : Menu grafico",
            "ESC : Uscita"
        ]
        
        start_y = SCREEN_HEIGHT - 160  # EN: Increased to make room for the new instruction
                                       # IT: Aumentato per fare spazio alla nuova istruzione
        for i, instruction in enumerate(instructions):
            self.renderer.draw_text(instruction, 10, start_y + i * 20, BLACK, 'small')
    
    def _draw_graphics_menu(self):
        """
        EN: Draw the menu for selecting the graphic quality
        IT: Disegna il menu per la selezione della qualità grafica
        """
        # EN: Semi-transparent background
        # IT: Sfondo semi-trasparente
        menu_x = SCREEN_WIDTH // 2 - 150
        menu_y = SCREEN_HEIGHT // 2 - 100
        menu_width = 300
        menu_height = 200
        
        # EN: Draw the background rectangle
        # IT: Disegna il rettangolo di sfondo
        self.renderer.draw_rectangle(menu_x, menu_y, menu_width, menu_height, WHITE)
        self.renderer.draw_rectangle_outline(menu_x, menu_y, menu_width, menu_height, BLACK, 2)
        
        # EN: Title
        # IT: Titolo
        title = "OPZIONI GRAFICHE"
        self.renderer.draw_text(title, menu_x + menu_width // 2, menu_y + 30, BLACK, 'large', center=True)
        
        # EN: Options
        # IT: Opzioni
        option1 = "1 - Molto bassa (vettoriale)"
        option2 = "2 - Alta (immagini)"
        
        # EN: Highlight the current option
        # IT: Evidenzia l'opzione corrente
        if self.graphics_mode == "very_low":
            option1 += " ✓"
        elif self.graphics_mode == "high":
            option2 += " ✓"
        
        self.renderer.draw_text(option1, menu_x + 20, menu_y + 80, BLACK, 'medium')
        self.renderer.draw_text(option2, menu_x + 20, menu_y + 110, BLACK, 'medium')
        
        # EN: Instructions
        # IT: Istruzioni
        instruction = "Premi G per chiudere"
        self.renderer.draw_text(instruction, menu_x + menu_width // 2, menu_y + 160, BLACK, 'small', center=True)
    
    def _draw_game_over_screen(self):
        """
        EN: Draw the game over screen
        IT: Disegna la schermata di game over
        """
        # EN: Dark red background to distinguish it from victory
        # IT: Sfondo rosso scuro per distinguerlo dalla vittoria
        self.renderer.draw_rectangle(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT, (139, 0, 0))
        
        # EN: Game Over text
        # IT: Testo Game Over
        self.renderer.draw_text(_("game_over"), SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80, WHITE, 'large', center=True)
        
        # EN: Defeat message
        # IT: Messaggio di sconfitta
        self.renderer.draw_text(_("dante_fallen"), SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40, YELLOW, 'medium', center=True)
        
        # EN: Instructions to return to the menu
        # IT: Istruzioni per tornare al menu
        self.renderer.draw_text(_("press_esc_menu"), SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, WHITE, 'medium', center=True)
        
        # EN: Final statistics
        # IT: Statistiche finali
        stats_y = SCREEN_HEIGHT // 2 + 50
        self.renderer.draw_text(f"{_('final_score_text')}: {self.player.score}", SCREEN_WIDTH // 2, stats_y, WHITE, 'small', center=True)
        self.renderer.draw_text(f"{_('coins_collected')}: {self.player.coins}", SCREEN_WIDTH // 2, stats_y + 30, WHITE, 'small', center=True)
        
        # EN: Final player mode
        # IT: Modalità finale del giocatore
        mode_text = {
            PlayerMode.SMALL: _("small_dante"),
            PlayerMode.LARGE: _("large_dante"),
            PlayerMode.FIRE: _("fire_dante")
        }
        final_mode = mode_text.get(self.player.mode, _("unknown_mode"))
        self.renderer.draw_text(f"{_('final_mode')}: {final_mode}", SCREEN_WIDTH // 2, stats_y + 60, WHITE, 'small', center=True)
    
    def _draw_victory_screen(self):
        """
        EN: Draw the victory screen
        IT: Disegna la schermata di vittoria
        """
        # EN: Golden background
        # IT: Sfondo dorato
        self.renderer.draw_rectangle(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT, (255, 215, 0))
        
        # EN: Victory text
        # IT: Testo di vittoria
        self.renderer.draw_text(_("level_completed"), SCREEN_WIDTH // 2 - 120, SCREEN_HEIGHT // 2 - 80, RED)
        self.renderer.draw_text(_("congratulations"), SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 40, GREEN)
        self.renderer.draw_text(_("press_esc_menu"), SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2, BLACK)
        
        # EN: Final statistics
        # IT: Statistiche finali
        stats_y = SCREEN_HEIGHT // 2 + 50
        self.renderer.draw_text(f"{_('final_score_text')}: {self.player.score}", SCREEN_WIDTH // 2 - 100, stats_y, BLACK)
        self.renderer.draw_text(f"{_('coins_collected')}: {self.player.coins}", SCREEN_WIDTH // 2 - 100, stats_y + 30, BLACK)
        
        # EN: Final player mode
        # IT: Modalità finale del giocatore
        mode_text = {
            PlayerMode.SMALL: _("small_dante"),
            PlayerMode.LARGE: _("large_dante"),
            PlayerMode.FIRE: _("fire_dante")
        }
        final_mode = mode_text.get(self.player.mode, _("unknown_mode"))
        self.renderer.draw_text(f"{_('final_mode')}: {final_mode}", SCREEN_WIDTH // 2 - 100, stats_y + 60, BLACK)

    def show_main_menu(self):
        """
        EN: Show the main menu
        IT: Mostra il menu principale
        """
        self.game_state = "MENU"
        self.main_menu.show()

    def show_graphics_options(self):
        """
        EN: Show the graphics options menu
        IT: Mostra il menu delle opzioni grafiche
        """
        self.graphics_options_menu.show()

    def set_graphics_mode(self, mode):
        """
        EN: Set the graphics mode
        IT: Imposta la modalità grafica
        """
        self.graphics_mode = mode
        print(f"Modalità grafica impostata: {mode}")
        
        # EN: Update the player size if it exists
        # IT: Aggiorna le dimensioni del giocatore se esiste
        if hasattr(self, 'player') and self.player is not None:
            self.player.update_graphics_mode(mode)
    
    def exit_game(self):
        """
        EN: Exit the game
        IT: Esce dal gioco
        """
        self.running = False
    
    def _cleanup(self):
        """
        EN: Clean up the game resources
        IT: Pulisce le risorse del gioco
        """
        print("Chiusura del gioco...")
        try:
            self.renderer.close()
        except:
            pass
    
    def pause(self):
        """
        EN: Pause the game
        IT: Mette in pausa il gioco
        """
        self.paused = True
    

    def resume(self):
        """
        EN: Resume the game from pause
        IT: Riprende il gioco dalla pausa
        """
        self.paused = False
    
    def start_game(self):
        """
        EN: Start the game
        IT: Avvia il gioco
        """
        self.restart()

    def restart(self):
        """
        EN: Restart the game
        IT: Riavvia il gioco
        """
        self.player = Player(100, SCREEN_HEIGHT - 200, "Dante", graphics_mode=self.graphics_mode, particle_system=self.particle_system)
        self.level = Level1()
        self._create_enemies()
        self.game_state = "PLAYING"
        self.level_completed = False  # Reset victory flag
        self.time_left = 400
        self.time_timer = 0
        self.renderer.root.focus_set()
        print("Gioco riavviato")
    
    def get_game_state(self) -> GameState:
        """
        EN: Return the current game state
        IT: Restituisce lo stato attuale del gioco
        """
        return self.game_state
    
    def is_running(self) -> bool:
        """
        EN: Check if the game is running
        IT: Controlla se il gioco è in esecuzione
        """
        return self.running
    
    def _draw_game(self):
        """
        EN: Draw the game elements
        IT: Disegna gli elementi del gioco
        """
        # EN: Draw background (pass camera_x for parallax)
        # IT: Disegna sfondo (passa camera_x per parallasse)
        self.renderer.draw_background(self.graphics_mode, self.camera_x)
        
        if self.level:
            self.level.draw(self.renderer, self.camera_x, self.graphics_mode)
        for enemy in self.enemies:
            if enemy.active:
                enemy.draw(self.renderer, self.camera_x)
        if self.player:
            self.player.draw(self.renderer, self.camera_x)
        
        # EN: Draw particles
        # IT: Disegna particelle
        self.particle_system.draw(self.renderer, self.camera_x)
        
        # EN: Post-processing for Very High mode
        # IT: Post-processing per la modalità Very High (qualita' grafica molto alta)
        if self.graphics_mode == "very_high":
            self.renderer.apply_post_processing()
        
        self._draw_ui()
