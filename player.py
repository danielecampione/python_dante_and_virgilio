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


from typing import List, Optional, Tuple
import random
from constants import *
from platform import Platform
from rectangle import Rectangle
from input_handler import InputHandler
from fireball import Fireball
from powerup import PowerUp
from big_dante_powerup import BigDantePowerUp
from fire_dante_powerup import FireDantePowerUp




"""
EN: Player class for Dante & Virgilio.
Manages the player character with movement, animation, and collisions.

IT: Classe Player per Dante & Virgilio.
Gestisce il personaggio del giocatore con movimento, animazione e collisioni.
"""
class Player:
    """EN: Class that manages the character Dante/Virgilio"""
    """IT: Classe che gestisce il personaggio Dante/Virgilio"""
    
    def __init__(self, x: int, y: int, name: str = "Dante", graphics_mode: str = "very_low", particle_system=None):
        self.name = name
        self.x = float(x)
        self.y = float(y)
        self.graphics_mode = graphics_mode  # EN: Saves the graphic mode
                                            # IT: Salva la modalità grafica
        self.particle_system = particle_system
        
        # EN:
        # Sets the base dimensions (always the same for small Dante)
        # In high graphic mode, slightly increases the dimensions but without exceeding those of the very low mode
        #
        # IT:
        # Imposta le dimensioni base (sempre uguali per Dante piccolo)
        # In modalità grafica alta, aumenta leggermente le dimensioni ma senza superare quelle della modalità molto bassa

        if graphics_mode == "high":
            self.width = PLAYER_WIDTH + 8
            self.height = PLAYER_HEIGHT + 8
        else:
            self.width = PLAYER_WIDTH
            self.height = PLAYER_HEIGHT
        
        # EN: Saves the base dimensions for reference
        # IT: Salva le dimensioni base per riferimento
        self.base_width = PLAYER_WIDTH
        self.base_height = PLAYER_HEIGHT
        
        # EN: Speed
        # IT: Velocità
        self.vel_x = 0.0
        self.vel_y = 0.0
        
        # EN: States
        # IT: Stati
        self.state = PlayerState.ON_GROUND
        self.mode = PlayerMode.SMALL
        self.direction = Direction.RIGHT
        
        # EN: Controls
        # IT: Controlli
        self.on_ground = True
        self.can_jump = True
        
        # EN: Animation
        # IT: Animazione
        self.animation_frame = 0
        self.animation_timer = 0
        
        # EN: Fireballs
        # IT: Palle di fuoco
        self.fireballs: List[Fireball] = []
        self.can_fire = True
        self.fire_cooldown = 0
        
        # EN: Power-up
        # IT: Power-up
        self.powerups: List[PowerUp] = []
        
        # EN: Statistics
        # IT: Statistiche
        self.lives = 3
        self.score = 0
        self.coins = 0
        
        # EN: Temporary invincibility
        # IT: Invincibilità temporanea
        self.invincible = False
        self.invincible_timer = 0
    
    def update_graphics_mode(self, graphics_mode: str):
        """EN: Updates the graphic mode and the player's dimensions"""
        """IT: Aggiorna la modalità grafica e le dimensioni del giocatore"""
        self.graphics_mode = graphics_mode
        
        # EN: Updates the dimensions based on the player's current mode
        # IT: Aggiorna le dimensioni in base alla modalità corrente del giocatore
        if self.mode == PlayerMode.SMALL:
            if graphics_mode == "high" or graphics_mode == "very_high":
                # EN: In high mode, slightly increase the dimensions but without exceeding those of the very low mode
                # IT: In modalità alta, aumenta leggermente le dimensioni ma senza superare quelle della modalità molto bassa
                self.width = self.base_width + 8   # 40
                self.height = self.base_height + 8 # 40
            else:
                self.width = self.base_width
                self.height = self.base_height
        elif self.mode == PlayerMode.LARGE:
            if graphics_mode == "high" or graphics_mode == "very_high":
                # EN: In high mode, slightly increase the height and adjust the width proportionally
                # IT: In modalità alta, aumenta leggermente altezza e adegua larghezza proporzionalmente
                self.width = self.base_width + 12      # EN: 44 (proportional to the height)
                                                       # IT: 44 (proporzionale all'altezza)
                self.height = self.base_height + 20    # EN: 52 (slightly taller but under 64)
                                                       # IT: 52 (leggermente più alto ma sotto 64)
            else:
                # EN: In low mode, use the standard increase
                # IT: In modalità bassa, usa l'aumento standard
                self.width = self.base_width
                self.height = self.base_height + 16
        elif self.mode == PlayerMode.FIRE:
            # EN: Fire Dante has the same dimensions as Big Dante
            # IT: Dante fuoco ha le stesse dimensioni di Dante grande
            if graphics_mode == "high":
                # EN: In high mode, slightly increase the height and adjust the width proportionally
                # IT: In modalità alta, aumenta leggermente altezza e adegua larghezza proporzionalmente
                self.width = self.base_width + 12      # EN: 44 (proportional to the height)
                                                       # IT: 44 (proporzionale all'altezza)
                self.height = self.base_height + 20    # EN: 52 (slightly taller but under 64)
                                                       # IT: 52 (leggermente più alto ma sotto 64)
            else:
                self.width = self.base_width
                self.height = self.base_height + 16
    
    def handle_input(self, input_handler: InputHandler):
        """EN: Manages the player's input"""
        """IT: Gestisce l'input del giocatore"""
        # EN: Reset horizontal speed
        # IT: Reset velocità orizzontale
        self.vel_x = 0
        
        # EN: Horizontal movement
        # IT: Movimento orizzontale
        direction = input_handler.get_movement_direction()
        if direction:
            speed = input_handler.get_movement_speed()
            if direction == Direction.LEFT:
                self.vel_x = -speed
                self.direction = Direction.LEFT
            elif direction == Direction.RIGHT:
                self.vel_x = speed
                self.direction = Direction.RIGHT
            
            # EN: Dust effect when running
            # IT: Effetto polvere durante la corsa
            if self.on_ground and abs(speed) > 0.3 and self.particle_system and self.graphics_mode != "very_low":
                if random.random() < 0.1:  # 10% chance per frame
                    offset_x = 0 if self.direction == Direction.RIGHT else self.width
                    self.particle_system.create_dust_puff(int(self.x + offset_x), int(self.y + self.height), count=1, color=(220, 220, 220))
        
        # EN: Jump
        # IT: Salto
        if input_handler.is_jumping() and self.can_jump and self.on_ground:
            # EN: Standard jump for all modes
            # IT: Salto standard per tutte le modalità
            self.vel_y = JUMP_VELOCITY
            self.state = PlayerState.JUMPING
            self.on_ground = False
            self.can_jump = False
        
        # EN: Releasing the jump key for variable jumps
        # IT: Rilascio del tasto salto per salti variabili
        if not input_handler.is_jumping():
            self.can_jump = True
            if self.vel_y < 0:  # EN: If the player is jumping upwards
                                # IT: Se sta saltando verso l'alto
                self.vel_y *= 0.5  # EN: Reduces the speed for shorter jumps
                                   # IT: Riduce la velocità per salti più corti
        
        # EN: Fire
        # IT: Fuoco
        if (input_handler.is_firing() and self.can_fire and 
            self.mode == PlayerMode.FIRE and len(self.fireballs) < MAX_FIREBALLS):
            self._fire_projectile()
    
    def _fire_projectile(self):
        """EN: Shoots a fireball"""
        """IT: Spara una palla di fuoco"""
        # EN: Starting position of the fireball
        # IT: Posizione di partenza della palla di fuoco
        fire_x = self.x + (self.width if self.direction == Direction.RIGHT else 0)
        fire_y = self.y + self.height // 2
        
        # EN: Create the fireball
        # IT: Crea la palla di fuoco
        fireball = Fireball(int(fire_x), int(fire_y), self.direction)
        self.fireballs.append(fireball)
        
        # EN: Set cooldown
        # IT: Imposta cooldown
        self.can_fire = False
        self.fire_cooldown = 15  # EN: Cooldown frame
                                 # IT: Frame di cooldown
    
    def update(self, platforms: List[Platform]):
        """EN: Updates the player's position and state"""
        """IT: Aggiorna la posizione e lo stato del giocatore"""
        # EN: Update fire cooldown
        # IT: Aggiorna cooldown del fuoco
        if self.fire_cooldown > 0:
            self.fire_cooldown -= 1
            if self.fire_cooldown == 0:
                self.can_fire = True
        
        # EN: Update invincibility
        # IT: Aggiorna invincibilità
        if self.invincible_timer > 0:
            self.invincible_timer -= 1
            if self.invincible_timer == 0:
                self.invincible = False
        
        # EN: Apply gravity
        # IT: Applica gravità
        self.vel_y += GRAVITY
        if self.vel_y > MAX_FALL_SPEED:
            self.vel_y = MAX_FALL_SPEED
        
        # EN: Update position
        # IT: Aggiorna posizione
        self.x += self.vel_x
        self.y += self.vel_y
        
        # EN: Check collisions with platforms
        # IT: Controllo collisioni con piattaforme
        self._check_collisions(platforms)
        
        # EN: Horizontal screen limits (only left limit to allow progression)
        # IT: Limiti orizzontali dello schermo (solo limite sinistro per permettere progressione)
        if self.x < 0:
            self.x = 0
        
        # EN: If it falls off the screen
        # IT: Se cade fuori dallo schermo
        if self.y > SCREEN_HEIGHT + 50:  # EN: Margin to avoid infinite loops
                                         # IT: Margine per evitare loop infiniti
            if self.lives > 0:
                self._die()
            # EN: If there are no more lives, the game over will be handled by the game loop
            # IT: Se non ha più vite, il game over sarà gestito dal game loop

        # EN: Update state
        # IT: Aggiorna stato
        self._update_state()
        
        # EN: Update animation
        # IT: Aggiorna animazione
        self._update_animation()
        
        # EN: Update fireballs
        # IT: Aggiorna palle di fuoco
        self._update_fireballs(platforms)
        
        # EN: Update power-ups
        # IT: Aggiorna i power-up
        self._update_powerups(platforms)
    
    def _check_collisions(self, platforms: List[Platform]):
        """
        EN: Check collisions with platforms
        IT: Controlla le collisioni con le piattaforme
        """
        self.on_ground = False
        player_rect = Rectangle(int(self.x), int(self.y), self.width, self.height)
        
        for platform in platforms:
            if not platform.is_destroyed() and player_rect.collides_with(platform.get_collision_rect()):
                platform_rect = platform.get_collision_rect()
                
                # EN: Collision from above (landing or standing)
                # IT: Collisione dall'alto (atterraggio o in piedi)
                is_landing = (self.vel_y > 0 and player_rect.bottom - self.vel_y <= platform_rect.top + 5)
                is_standing = (abs(self.vel_y) <= 0.1 and abs(player_rect.bottom - platform_rect.top) <= 2)
                
                if (is_landing or is_standing):
                    # EN: Can land on all solid platforms, but not on clouds
                    # IT: Può atterrare su tutte le piattaforme solide, ma non sulle nuvole
                    if platform.can_stand_on() and platform.platform_type != "cloud":
                        self.y = float(platform_rect.top - self.height)
                        self.vel_y = 0
                        
                        # EN: Dust effect on landing (only if falling fast enough)
                        # IT: Effetto polvere all'atterraggio (solo se cade abbastanza velocemente)
                        if not self.on_ground and self.particle_system and self.graphics_mode != "very_low":
                             # EN: Only create dust if falling speed is significant (more than 1 frame of gravity)
                             # IT: Crea polvere solo se la velocità di caduta è significativa (più di 1 frame di gravità)
                             if self.vel_y > GRAVITY * 2:
                                self.particle_system.create_dust_puff(int(self.x + self.width/2), int(self.y + self.height), count=5)

                        self.on_ground = True
                        self.can_jump = True  # EN: Reset jump ability when landing
                                              # IT: Reimposta la capacità di salto quando si atterra
                
                # EN: Collision from below (head hit)
                # IT: Collisione dal basso (colpo alla testa)
                elif (self.vel_y < 0 and 
                      player_rect.top - self.vel_y >= platform_rect.bottom - 5 and
                      player_rect.center_x >= platform_rect.left and 
                      player_rect.center_x <= platform_rect.right):
                    # EN: For solid blocks (solid_brick) - only bounce without effects
                    # IT: Per blocchi solidi (solid_brick) - solo rimbalzo senza effetti
                    if platform.platform_type == "solid_brick":
                        # EN: Solid bricks must always block Dante from below
                        # IT: I solid_brick devono sempre bloccare Dante dal basso
                        # EN: Ensure position is correct and prevent passing through
                        # IT: Assicuriamoci che la posizione sia corretta e che non possa attraversarli
                        self.y = float(platform_rect.bottom)
                        self.vel_y = 0
                        # EN: Don't call hit_from_below for solid_brick to avoid unwanted changes
                        # IT: Non chiamare hit_from_below per solid_brick per evitare modifiche indesiderate
                    # EN: For blocks that can be hit (question, brick, power_brick, fire_brick)
                    # IT: Per blocchi che possono essere colpiti (question, brick, power_brick, fire_brick)
                    elif platform.platform_type in ["question", "brick", "power_brick", "fire_brick"]:
                        self.y = float(platform_rect.bottom)
                        self.vel_y = 0
                        # EN: Hit the block
                        # IT: Colpisce il blocco
                        result = platform.hit_from_below(self.mode)
                        if result:
                            self._handle_block_hit(result, platform_rect.x, platform_rect.y, platform_rect.width)
                    # EN: Explicit handling for all other solid platform types
                    # IT: Gestione esplicita per tutti gli altri tipi di piattaforma solida
                    elif platform.solid and not platform.can_pass_through_from_below():
                        self.y = float(platform_rect.bottom)
                        self.vel_y = 0
                
                # EN: Side collisions - only for solid, non-passable platforms
                # IT: Collisioni laterali - solo per piattaforme solide non attraversabili
                # EN: Exclude side collisions when Dante is above the bricks
                # IT: Escludi collisioni laterali quando Dante è sopra i mattoncini
                elif self.vel_x > 0:  # EN: Movement to the right
                                      # IT: Movimento verso destra
                    # EN: Do not block lateral movement if Dante is above the block
                    # IT: Non bloccare il movimento laterale se Dante è sopra il blocco
                    player_is_above = player_rect.bottom <= platform_rect.top + 10
                    # EN: Check if the platform should block lateral movement
                    # IT: Controlla se la piattaforma deve bloccare il movimento laterale
                    should_block = False
                    if platform.platform_type in ["ground", "pipe", "solid_brick"]:
                        should_block = True
                    elif platform.platform_type in ["brick", "power_brick", "fire_brick"]:
                        # EN: Bricks always block laterally, even if destructible
                        # IT: I mattoni bloccano sempre lateralmente, anche se distruggibili
                        should_block = not platform.is_destroyed()
                    elif platform.platform_type in ["question", "used_question"]:
                        # EN: Question blocks always block laterally
                        # IT: I blocchi question bloccano sempre lateralmente
                        should_block = True
                    
                    if (should_block and 
                        player_rect.left - self.vel_x < platform_rect.left and
                        not player_is_above):
                        self.x = float(platform_rect.left - self.width)
                        self.vel_x = 0
                elif self.vel_x < 0:  # EN: Movement to the left
                                      # IT: Movimento verso sinistra
                    # EN: Do not block lateral movement if Dante is above the block
                    # IT: Non bloccare il movimento laterale se Dante è sopra il blocco
                    player_is_above = player_rect.bottom <= platform_rect.top + 10
                    # EN: Check if the platform should block lateral movement
                    # IT: Controlla se la piattaforma deve bloccare il movimento laterale
                    should_block = False
                    if platform.platform_type in ["ground", "pipe", "solid_brick"]:
                        should_block = True
                    elif platform.platform_type in ["brick", "power_brick", "fire_brick"]:
                        # EN: Bricks always block laterally, even if destructible
                        # IT: I mattoni bloccano sempre lateralmente, anche se distruggibili
                        should_block = not platform.is_destroyed()
                    elif platform.platform_type in ["question", "used_question"]:
                        # EN: Question blocks always block laterally
                        # IT: I blocchi question bloccano sempre lateralmente
                        should_block = True
                    
                    if (should_block and 
                        player_rect.right - self.vel_x > platform_rect.right and
                        not player_is_above):
                        self.x = float(platform_rect.right)
                        self.vel_x = 0
    
    def _handle_block_hit(self, result: str, platform_x: int = 0, platform_y: int = 0, platform_width: int = 32):
        """
        EN: Handles the result of hitting a block
        IT: Gestisce il risultato del colpo a un blocco
        """
        if result == "coin":
            self.coins += 1
            self.score += 100
        elif result == "mushroom":
            if self.mode == PlayerMode.SMALL:
                self.mode = PlayerMode.LARGE
                self.height = PLAYER_HEIGHT + 16
                self.score += 1000

        elif result == "fire_flower":
            # EN: Create a moving fire power-up (blue orb or Brunetto Latini book)
            # IT: Crea un power-up fuoco che si muove (pallino blu o libro Brunetto Latini)
            self.add_powerup(platform_x, platform_y - 16, "fire_flower", platform_width)
        elif result == "green_mushroom":
            # EN: Create a moving green power-up
            # IT: Crea un power-up verde che si muove
            self.add_powerup(platform_x, platform_y - 16, "green_mushroom", platform_width)
        elif result == "break":
            self.score += 50
            # EN: Debris effect
            # IT: Effetto detriti
            if self.particle_system and self.graphics_mode != "very_low":
                self.particle_system.create_brick_debris(platform_x + platform_width//2, platform_y + 16, (205, 133, 63))
    
    def _update_state(self):
        """
        EN: Update the player's state
        IT: Aggiorna lo stato del giocatore
        """
        if self.on_ground:
            self.state = PlayerState.ON_GROUND
        elif self.vel_y < 0:
            self.state = PlayerState.JUMPING
        else:
            self.state = PlayerState.FALLING
    
    def _update_animation(self):
        """
        EN: Update the player's animation
        IT: Aggiorna l'animazione del giocatore
        """
        if abs(self.vel_x) > 0:
            self.animation_timer += 1
            if self.animation_timer >= ANIMATION_SPEED:
                self.animation_frame = (self.animation_frame + 1) % MAX_ANIMATION_FRAMES
                self.animation_timer = 0
        else:
            self.animation_frame = 0
    
    def _update_fireballs(self, platforms: List[Platform]):
        """
        EN: Update the fireballs
        IT: Aggiorna le palle di fuoco
        """
        for fireball in self.fireballs[:]:
            fireball.update(platforms)
            if not fireball.active:
                self.fireballs.remove(fireball)
    
    def _update_powerups(self, platforms: List[Platform]):
        """
        EN: Update the power-ups
        IT: Aggiorna i power-up
        """
        for powerup in self.powerups[:]:
            powerup.update(platforms)
            if not powerup.active:
                self.powerups.remove(powerup)
            # Controlla se il giocatore tocca il power-up
            elif powerup.get_rect().collides_with(self.get_rect()):
                self._collect_powerup(powerup)
                powerup.active = False
                self.powerups.remove(powerup)
    
    def _collect_powerup(self, powerup: PowerUp):
        """
        EN: Handles the collection of a power-up
        IT: Gestisce la raccolta di un power-up
        """
        if powerup.power_type == "green_mushroom":
            # EN: Transform Dante into Super Dante
            # IT: Trasforma Dante in Super Dante
            if self.mode == PlayerMode.SMALL:
                old_height = self.height
                self.mode = PlayerMode.LARGE
                
                # EN: Calculate the new dimensions based on the graphic mode
                # IT: Calcola le nuove dimensioni in base alla modalità grafica
                if self.graphics_mode == "high":
                    # EN: In high mode, slightly increase height and adjust width proportionally
                    # IT: In modalità alta, aumenta leggermente l'altezza e adegua la larghezza proporzionalmente
                    self.width = self.base_width + 12      # EN: 44 (proportional to the height)
                    # IT: 44 (proporzionale all'altezza)
                    self.height = self.base_height + 20    # EN: 52 (slightly taller but below 64)
                    # IT: 52 (leggermente più alto ma sotto 64)
                else:
                    # EN: In low mode, use the standard increase
                    # IT: In modalità bassa, usa l'aumento standard
                    self.width = self.base_width
                    self.height = self.base_height + 16
                
                # EN: Adjust position to prevent it from ending up in the ground
                # IT: Aggiusta posizione per evitare che finisca nel terreno
                height_increase = self.height - old_height
                self.y -= height_increase
                
                self.score += 1000
        
        elif powerup.power_type == "fire_flower":
            # EN: Transform Dante into Fire Dante
            # IT: Trasforma Dante in Fire Dante
            old_height = self.height
            self.mode = PlayerMode.FIRE
            
            # EN: Calculate the new dimensions based on the graphic mode
            # IT: Calcola le nuove dimensioni in base alla modalità grafica
            if self.graphics_mode == "high":
                # EN: In high mode, Fire Dante has the same dimensions as Super Dante
                # IT: In modalità alta, Fire Dante ha le stesse dimensioni di Super Dante
                self.width = self.base_width + 12      # EN: 44 (proportional to the height)
                                                       # IT: 44 (proporzionale all'altezza)
                self.height = self.base_height + 20    # EN: 52 (slightly taller but below 64)
                                                       # IT: 52 (leggermente più alto ma sotto 64)
            else:
                # EN: In low mode, Fire Dante has the same dimensions as Super Dante
                # IT: In modalità bassa, Fire Dante ha le stesse dimensioni di Super Dante
                self.width = self.base_width
                self.height = self.base_height + 16
            
            # EN: Adjust position to prevent it from ending up in the ground
            # IT: Aggiusta posizione per evitare che finisca nel terreno
            height_increase = self.height - old_height
            self.y -= height_increase
            
            self.score += 1000
    
    def add_powerup(self, x: int, y: int, power_type: str = "green_mushroom", platform_width: int = 32):
        """
        EN: Adds a new power-up
        IT: Aggiunge un nuovo power-up
        """
        # EN: Calculate the direction based on the player's position relative to the center of the brick
        # IT: Calcola la direzione basata sulla posizione del giocatore rispetto al centro del mattone
        platform_center_x = x + platform_width // 2
        player_center_x = self.x + self.width // 2
        
        # EN: If the player is on the left half of the brick, the power-up goes to the right
        # IT: Se il giocatore è nella metà sinistra del mattone, il power-up va verso destra
        if player_center_x < platform_center_x:
            direction = 1  # EN: To the right
                           # IT: Verso destra
        else:
            direction = -1  # EN: To the left
                            # IT: Verso sinistra
        
        if power_type == "green_mushroom":
            powerup = BigDantePowerUp(x, y, direction)
        elif power_type == "fire_flower":
            powerup = FireDantePowerUp(x, y, direction)
        else:
            powerup = PowerUp(x, y, power_type, direction)
            
        self.powerups.append(powerup)
    
    def _die(self):
        """
        EN: Handles the player's death
        IT: Gestisce la morte del giocatore
        """
        self.lives -= 1
        if self.lives > 0:
            self._respawn()
        # EN: If lives <= 0, the game should handle the game over
        # IT: Se lives <= 0, il gioco dovrebbe gestire il game over
    
    def _respawn(self):
        """
        EN: Handles the player's respawn without moving them from the current position
        IT: Gestisce il respawn del giocatore senza spostarlo dalla posizione attuale
        """
        # EN: We no longer move Dante to the initial position
        # EN: Keep the current position (x, y remain unchanged)
        # IT: Non spostiamo più Dante alla posizione iniziale
        # IT: Manteniamo la posizione attuale (x, y rimangono invariate)
        self.vel_x = 0.0
        self.vel_y = 0.0
        self.on_ground = False
        self.mode = PlayerMode.SMALL
        # EN: Restore the correct size for small Dante based on the graphic mode
        # IT: Ripristina le dimensioni corrette per Dante piccolo in base alla modalità grafica
        if self.graphics_mode == "high":
            self.width = self.base_width + 8   # 40
            self.height = self.base_height + 8 # 40
        else:
            self.width = self.base_width
            self.height = self.base_height
        self.fireballs.clear()
        
        # EN: Temporary invincibility
        # IT: Invincibilità temporanea
        self.invincible = True
        self.invincible_timer = 120  # EN: 2 seconds at 60 FPS
                                     # IT: 2 secondi a 60 FPS
    
    def take_damage(self):
        """
        EN: The player takes damage
        IT: Il giocatore subisce danno
        """
        if self.invincible:
            return
        
        if self.mode == PlayerMode.FIRE:
            # EN: Fire Dante turns back into Small Dante when hit
            # IT: Dante fuoco torna a essere Dante piccolo quando viene colpito
            self.mode = PlayerMode.SMALL
            # EN: Return to the correct size for Small Dante based on the graphic mode
            # IT: Torna alle dimensioni corrette per Dante piccolo in base alla modalità grafica
            self.update_graphics_mode(self.graphics_mode)
        elif self.mode == PlayerMode.LARGE:
            self.mode = PlayerMode.SMALL
            # EN: Return to the correct size for Small Dante based on the graphic mode
            # IT: Torna alle dimensioni corrette per Dante piccolo in base alla modalità grafica
            self.update_graphics_mode(self.graphics_mode)
        else:
            # EN: Only when Dante is SMALL he truly dies
            # IT: Solo quando è SMALL muore davvero
            self._die()
            return  # EN: Do not continue if Dante is dead
                    # IT: Non continuare se è morto
        
        # EN: Temporary invincibility (only if Dante is not dead)
        # IT: Invincibilità temporanea (solo se non è morto)
        self.invincible = True
        self.invincible_timer = 120
    
    def get_rect(self) -> Rectangle:
        """
        EN: Returns the player's collision rectangle
        IT: Restituisce il rettangolo di collisione del giocatore
        """
        # EN: In high graphic mode, reduce lateral solidity by 20% to avoid the "feet in the void" effect
        # IT: In modalità grafica alta, riduci la solidità laterale del 20% per evitare l'effetto "piedi nel vuoto"
        if self.graphics_mode == "high":
            width_reduction = int(self.width * 0.2)  # EN: 20% reduction
                                                     # IT: Riduzione del 20%
            x_offset = width_reduction // 2  # EN: Center the reduction
                                             # IT: Centra la riduzione
            return Rectangle(int(self.x) + x_offset, int(self.y), self.width - width_reduction, self.height)
        else:
            return Rectangle(int(self.x), int(self.y), self.width, self.height)
    
    def get_fireballs(self) -> List[Fireball]:
        """
        EN: Returns the list of active fireballs
        IT: Restituisce la lista delle palle di fuoco attive
        """
        return [f for f in self.fireballs if f.active]
    
    def draw(self, renderer, camera_x: float = 0):
        """
        EN: Draws the player and their fireballs
        IT: Disegna il giocatore e le sue palle di fuoco
        """
        # EN: Calculate position relative to the camera
        # IT: Calcola posizione relativa alla camera
        screen_x = int(self.x - camera_x)
        screen_y = int(self.y)
        
        # EN: Get the game instance to access graphic options
        # IT: Ottieni l'istanza del gioco per accedere alle opzioni grafiche
        game_instance = getattr(renderer, 'game_instance', None)
        graphics_mode = getattr(game_instance, 'graphics_mode', 'very_low') if game_instance else 'very_low'
        
        # EN: Draw the player only if visible on screen and not blinking
        # IT: Disegna il giocatore solo se è visibile sullo schermo e non sta lampeggiando
        if -self.width <= screen_x <= SCREEN_WIDTH:
            # EN: Blinking effect when invincible — only Dante blinks, not power-ups
            # IT: Effetto lampeggiante se invincibile — lampeggia solo Dante, non i power-up
            should_draw_player = not (self.invincible and (self.invincible_timer // 5) % 2 == 0)
            
            if should_draw_player:
                renderer.draw_player(
                    screen_x, screen_y, self.width, self.height,
                    self.direction, self.animation_frame, self.name, self.mode,
                    graphics_mode, game_instance
                )
        
        # EN: Always draw fireballs (they should not blink)
        # IT: Disegna sempre le palle di fuoco (non devono lampeggiare)
        for fireball in self.fireballs:
            fireball.draw(renderer, camera_x)
        
        # EN: Always draw power-ups (they should not blink)
        # IT: Disegna sempre i power-up (non devono lampeggiare)
        for powerup in self.powerups:
            powerup.draw(renderer, camera_x, graphics_mode)
    
    def get_stats(self) -> dict:
        """
        EN: Returns the player's statistics
        IT: Restituisce le statistiche del giocatore
        """
        return {
            'lives': self.lives,
            'score': self.score,
            'coins': self.coins,
            'mode': self.mode.name,
            'state': self.state.name,
            'position': (int(self.x), int(self.y))
        }
