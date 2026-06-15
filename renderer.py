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

from PIL import Image, ImageDraw, ImageFont, ImageTk, ImageFilter
import tkinter as tk
from typing import Tuple, List, Optional
import random
import math
from constants import *
from dante_foot import DanteFoot
from flock import Flock


"""
EN:
Renderer class for Dante & Virgilio.
Manages rendering with Pillow instead of Pygame.

IT:
Classe Renderer per Dante & Virgilio.
Gestisce il rendering con Pillow invece di Pygame.
"""
class TextureCache:
    """
    EN: Cache for procedural textures to improve performance
    IT: Cache per texture procedurali per migliorare le prestazioni
    """
    def __init__(self):
        self.textures = {}
        
    def get_gradient(self, width, height, color1, color2, direction='vertical'):
        key = f"grad_{width}_{height}_{color1}_{color2}_{direction}"
        if key in self.textures:
            return self.textures[key]
            
        image = Image.new('RGB', (width, height), color1)
        draw = ImageDraw.Draw(image)
        
        r1, g1, b1 = color1
        r2, g2, b2 = color2
        
        if direction == 'vertical':
            for y in range(height):
                r = int(r1 + (r2 - r1) * y / height)
                g = int(g1 + (g2 - g1) * y / height)
                b = int(b1 + (b2 - b1) * y / height)
                draw.line([(0, y), (width, y)], fill=(r, g, b))
        else:
            for x in range(width):
                r = int(r1 + (r2 - r1) * x / width)
                g = int(g1 + (g2 - g1) * x / width)
                b = int(b1 + (b2 - b1) * x / width)
                draw.line([(x, 0), (x, height)], fill=(r, g, b))
                
        self.textures[key] = image
        return image

    def get_noise(self, width, height, color, intensity=20):
        key = f"noise_{width}_{height}_{color}_{intensity}"
        if key in self.textures:
            return self.textures[key]
            
        image = Image.new('RGB', (width, height), color)
        pixels = image.load()
        
        r, g, b = color
        
        for y in range(height):
            for x in range(width):
                noise = random.randint(-intensity, intensity)
                pixels[x, y] = (
                    max(0, min(255, r + noise)),
                    max(0, min(255, g + noise)),
                    max(0, min(255, b + noise))
                )
        
        self.textures[key] = image
        return image

"""
EN:
Class to manage game rendering with Pillow and Tkinter.

IT:
Classe per gestire il rendering del gioco con Pillow e Tkinter.
"""
class Renderer:
    
    def __init__(self, width: int = SCREEN_WIDTH, height: int = SCREEN_HEIGHT, root: tk.Tk = None):
        self.width = width
        self.height = height
        
        # EN: Use the provided window or create a new one
        # IT: Usa la finestra fornita o creane una nuova
        if root is not None:
            self.root = root
        else:
            self.root = tk.Tk()
            self.root.title("Dante & Virgilio - Python Version")
            self.root.geometry(f"{width}x{height}")
            self.root.resizable(False, False)
        
        # EN: Canvas for rendering
        # IT: Canvas per il rendering
        self.canvas = tk.Canvas(self.root, width=width, height=height, bg='lightblue')
        self.canvas.pack()
        
        # EN: Main image
        # IT: Immagine principale
        self.image = Image.new('RGB', (width, height), SKY_BLUE)
        self.draw = ImageDraw.Draw(self.image)
        
        # EN: Texture cache
        # IT: Cache delle texture
        self.texture_cache = TextureCache()
        
        # EN: Image cache for loaded assets
        # IT: Cache delle immagini per gli asset caricati
        self.image_cache = {}
        
        # EN: Font for text
        # IT: Font per il testo
        try:
            self.font = ImageFont.truetype("arial.ttf", 16)
            self.font_small = ImageFont.truetype("arial.ttf", 12)
            self.font_large = ImageFont.truetype("arial.ttf", 32)
        except:
            self.font = ImageFont.load_default()
            self.font_small = ImageFont.load_default()
            self.font_large = ImageFont.load_default()
        
        # EN: Variables for frame rate control
        # IT: Variabili per il controllo del frame rate
        self.last_update = 0
        self.frame_time = 1000 // FPS  # EN: Milliseconds per frame
                                       # IT: Millisecondi per frame
    
    def clear_screen(self, color: Tuple[int, int, int] = SKY_BLUE):
        """
        EN: Clears the screen with a background color
        IT: Pulisce lo schermo con un colore di sfondo
        """
        self.image = Image.new('RGB', (self.width, self.height), color)
        self.draw = ImageDraw.Draw(self.image)
    
    def draw_background(self, graphics_mode: str = "very_low", camera_x: int = 0):
        """
        EN: Draws the game background
        IT: Disegna lo sfondo del gioco
        """
        if graphics_mode == "high":
            # EN: Gradient sky for High mode
            # IT: Cielo sfumato per modalità High
            sky_gradient = self.texture_cache.get_gradient(self.width, self.height, (0, 50, 150), (135, 206, 250))
            self.image.paste(sky_gradient, (0, 0))
        elif graphics_mode == "very_high":
            # EN: Parallax Background for Very High mode
            # IT: Sfondo Parallasse per modalità Molto Alta
            
            # EN: Layer 0: Deep Sky (Static) - Noon
            # IT: Layer 0: Cielo Profondo (Statico) - Mezzogiorno
            sky_gradient = self.texture_cache.get_gradient(self.width, self.height, (30, 144, 255), (135, 206, 250))
            self.image.paste(sky_gradient, (0, 0))
            
            # EN: Layer 0.5: Sun Glow (New)
            # IT: Layer 0.5: Bagliore del Sole (Nuovo)
            self._draw_sun_glow(self.width - 100, 100)
            
            # EN: Layer 0.8: Distant Clouds (Slowest)
            # IT: Layer 0.8: Nuvole Lontane (Le Più Lente)
            # EN: Use a fixed seed (0) to keep the shape constant, but scroll the position
            # IT: Usa un seed fisso (0) per mantenere la forma costante, ma scorri la posizione
            scroll_x_clouds = int(camera_x * 0.05) % self.width
            self._draw_cloud_procedural(-scroll_x_clouds, 50, self.width, 100, "high", 0)
            self._draw_cloud_procedural(-scroll_x_clouds + self.width, 50, self.width, 100, "high", 0)
            
            # EN: Layer 1: Distant Mountains (Slowest)
            # IT: Layer 1: Montagne Lontane (Le Più Lente)
            scroll_x_1 = int(camera_x * 0.1) % self.width
            self._draw_mountains(self.height - 200, (119, 136, 153), scroll_x_1)
            
            # EN: Layer 2: Hills (Medium)
            # IT: Layer 2: Colline (Velocità Media)
            scroll_x_2 = int(camera_x * 0.3) % self.width
            self._draw_hills(self.height - 100, (50, 205, 50), scroll_x_2)
            
            # EN: Layer 2.5: Birds (New)
            # IT: Layer 2.5: Uccelli (Nuovo)
            self._draw_birds()
            
            # EN: Layer 3: Sun/Moon (Static position in sky)
            # IT: Layer 3: Sole/Luna (Posizione statica nel cielo)
            self.draw_circle(self.width - 100, 100, 40, (255, 255, 0)) # EN: Sun
                                                                       # IT: Sole

        elif graphics_mode == "low":
            # EN: Simple gradient for Low mode (3 bands)
            # IT: Sfumatura semplice per modalità Low (3 bande)
            self.draw_rectangle(0, 0, self.width, self.height // 3, (100, 149, 237)) # Cornflower Blue
            self.draw_rectangle(0, self.height // 3, self.width, self.height // 3, (135, 206, 250)) # Light Sky Blue
            self.draw_rectangle(0, 2 * self.height // 3, self.width, self.height // 3, (176, 224, 230)) # Powder Blue
        else:
            self.clear_screen(SKY_BLUE)

    def _draw_mountains(self, base_y, color, scroll_x):
        # EN: Simple procedural mountains
        # IT: Montagne procedurali semplici
        points = []
        points.append((0, self.height))
        for x in range(0, self.width + 50, 50):
            # EN: Use sine waves for deterministic shape based on world position
            # IT: Usa onde sinusoidali per una forma deterministica basata sulla posizione nel mondo
            world_x = x + scroll_x
            height = 100 + 50 * math.sin(world_x * 0.01) + 20 * math.sin(world_x * 0.03)
            points.append((x, base_y - height))
        points.append((self.width, self.height))
        self.draw.polygon(points, fill=color)

    def _draw_hills(self, base_y, color, scroll_x):
        # EN: Simple procedural hills
        # IT: Colline procedurali semplici
        points = []
        points.append((0, self.height))
        for x in range(0, self.width + 50, 50):
            world_x = x + scroll_x
            height = 50 + 30 * math.sin(world_x * 0.02)
            points.append((x, base_y - height))
        points.append((self.width, self.height))
        self.draw.polygon(points, fill=color)

    def draw_shadow(self, x, y, width, height):
        """
        EN: Draws a shadow for an entity
        IT: Disegna un'ombra per un'entità
        """
        # EN: Elliptical shadow
        # IT: Ombra ellittica
        shadow_color = (0, 0, 0, 100) # EN: Semi-transparent black
                                      # IT: Nero semitrasparente
        # EN: Note: PIL drawing doesn't support alpha directly on draw.ellipse without RGBA mode
        #      We are usually in RGB mode. To do this properly we need an overlay.
        #      For now, simulate with dark grey if no alpha, or use a separate layer if possible.
        #      Since we use self.image which is likely RGB, we can't do real alpha blending easily
        #      without converting to RGBA, compositing, and converting back, which is slow.
        #      Approximation: Draw a dark ellipse.

        # IT: Nota: il disegno di PIL non supporta l'alpha direttamente su draw.ellipse senza la modalità RGBA
        #      Di solito siamo in modalità RGB. Per farlo correttamente servirebbe un livello separato.
        #      Per ora, si simula con un grigio scuro se non c’è alpha, oppure si usa un layer separato se possibile.
        #      Poiché self.image è probabilmente in RGB, non possiamo fare un vero alpha blending facilmente
        #      senza convertire in RGBA, comporre e riconvertire, operazione lenta.
        #      Approssimazione: Disegnare un’ellisse scura.

        self.draw.ellipse([x, y + height - 5, x + width, y + height + 5], fill=(50, 50, 50))

    def apply_post_processing(self):
        """
        EN: Apply post-processing effects (Vignette, Bloom-like)
        IT: Applica effetti di post-processing (Vignette, simil-Bloom)
        """
        # EN: Vignette
        #      Create a radial gradient mask.
        #      This is expensive to do every frame in Python.
        #      Optimization: Create it once and cache it.
        #
        # IT: Vignettatura
        #      Crea una maschera a gradiente radiale.
        #      È costoso farlo ad ogni frame in Python.
        #      Ottimizzazione: creala una volta sola e mettila in cache.
        if not hasattr(self, 'vignette_layer'):
            self.vignette_layer = Image.new('RGBA', (self.width, self.height), (0,0,0,0))
            # EN: ... create vignette ...
            #      For simplicity and performance, just draw semi-transparent rectangles at the corners,
            #      or skip entirely if it’s too slow.
            #
            # IT: ... creare la vignettatura ...
            #      Per semplicità e prestazioni, disegna solo rettangoli semitrasparenti negli angoli
            #      oppure salta del tutto se è troppo lento.
            pass
        
        # EN: Simple vignette using drawing
        #      Draw dark borders
        #
        # IT: Vignettatura semplice usando il drawing
        #      Disegna bordi scuri
        border_color = (0, 0, 0)
        # EN: We can't do alpha blending easily on the main image if it's RGB.
        #      Let's assume we want to keep it simple for performance.
        #
        # IT: Non possiamo fare facilmente l'alpha blending sull'immagine principale se è in RGB.
        #      Supponiamo quindi di mantenerlo semplice per motivi di prestazioni.
        pass

    def draw_rectangle(self, x: int, y: int, width: int, height: int, 
                      color: Tuple[int, int, int], outline: Optional[Tuple[int, int, int]] = None):
        """
        EN: Draws a rectangle
        IT: Disegna un rettangolo
        """
        coords = [x, y, x + width, y + height]
        self.draw.rectangle(coords, fill=color, outline=outline)
    
    def draw_circle(self, x: int, y: int, radius: int, color: Tuple[int, int, int],
                   outline: Optional[Tuple[int, int, int]] = None):
        """
        EN: Draws a circle
        IT: Disegna un cerchio
        """
        coords = [x - radius, y - radius, x + radius, y + radius]
        self.draw.ellipse(coords, fill=color, outline=outline)
    
    def draw_text(self, text: str, x: int, y: int, color: Tuple[int, int, int] = BLACK,
                 font_size: str = 'normal', center: bool = False):
        """
        EN: Draws text
        IT: Disegna del testo
        """
        if font_size == 'large':
            font = self.font_large
        elif font_size == 'medium':
            font = self.font
        elif font_size == 'small':
            font = self.font_small
        else:
            font = self.font
        
        if center:
            # EN: Calculate the text width to center it
            # IT: Calcola la larghezza del testo per centrarlo
            bbox = self.draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            x = x - text_width // 2
        
        self.draw.text((x, y), text, fill=color, font=font)
    
    def draw_player(self, x: int, y: int, width: int, height: int, 
                   direction: Direction, animation_frame: int, 
                   player_name: str = "Dante", mode: PlayerMode = PlayerMode.SMALL,
                   graphics_mode: str = "very_low", game_instance=None):
        """
        EN: Draws the player
        IT: Disegna il giocatore
        """
        # EN: Shadow for Very High mode
        #      Shadow for Very High mode - REMOVED as per user request to match High mode
        #      if graphics_mode == "very_high":
        #          self.draw_shadow(x, y, width, height)

        # IT: Ombra per la modalità Very High
        #      Ombra per la modalità Very High - RIMOSSA su richiesta dell’utente per uniformarla alla modalità High
        #      if graphics_mode == "very_high":
        #          self.draw_shadow(x, y, width, height)

        # EN: High/Very High Quality Graphics (Images)
        # IT: Grafica Alta/Molto Alta Qualità (Immagini)
        if (graphics_mode == "high" or graphics_mode == "very_high") and game_instance is not None:
            image_name = self._get_player_image_name(player_name, direction, mode)
            if image_name:
                try:
                    import os
                    img_path = os.path.join(os.path.dirname(__file__), "img", image_name)
                    if os.path.exists(img_path):
                        # EN: Load and resize the image
                        # IT: Carica e ridimensiona l'immagine
                        pil_image = Image.open(img_path)
                        pil_image = pil_image.resize((width, height), Image.Resampling.LANCZOS if hasattr(Image, 'Resampling') else Image.LANCZOS)
                        
                        # EN: Convert to RGBA if necessary
                        # IT: Converti in RGBA se necessario
                        if pil_image.mode != 'RGBA':
                            pil_image = pil_image.convert('RGBA')
                        
                        # EN: Paste onto the main image
                        # IT: Paste sull'immagine principale
                        self.image.paste(pil_image, (x, y), pil_image)
                        return
                except Exception as e:
                    print(f"Errore nel caricamento dell'immagine {image_name}: {e}")
                    # EN: Fallback to vector graphics
                    # IT: Fallback alla grafica vettoriale
        
        # EN: Vector graphics (very low mode or fallback)
        # EN: Base color
        #
        # IT: Grafica vettoriale (modalità molto bassa o fallback)
        # IT: Colore base
        color = RED if player_name == "Dante" else GREEN
        
        # EN: Main body
        # IT: Corpo principale
        self.draw_rectangle(x, y, width, height, color)
        
        # EN: Eyes
        # IT: Occhi
        eye_size = 3
        if direction == Direction.RIGHT:
            eye_x = x + width - 8
        else:
            eye_x = x + 6
        
        self.draw_circle(eye_x, y + 8, eye_size, WHITE)
        self.draw_circle(eye_x, y + 8, 1, BLACK)
        
        # EN: Feet (walking animation)
        # IT: Piedi (animazione camminata)
        if animation_frame == 1:
            foot_y = y + height - 4
            
            # EN: Use DanteFoot class to draw feet
            # IT: Usa la classe DanteFoot per disegnare i piedi
            left_foot = DanteFoot()
            left_foot.draw(self, x + 2, foot_y)
            
            right_foot = DanteFoot()
            right_foot.draw(self, x + width - 10, foot_y)
        
        # EN: Hat (if mode is LARGE or FIRE)
        # IT: Cappello (se modalità LARGE o FIRE)
        if mode in [PlayerMode.LARGE, PlayerMode.FIRE]:
            hat_color = RED if player_name == "Dante" else GREEN
            if mode == PlayerMode.FIRE:
                hat_color = ORANGE
            self.draw_rectangle(x, y - 8, width, 8, hat_color)
    
    def _get_player_image_name(self, player_name: str, direction: Direction, mode: PlayerMode) -> str:
        """
        EN: Returns the image filename for the player
        IT: Restituisce il nome del file immagine per il giocatore
        """
        if player_name.lower() == "dante":
            if direction == Direction.RIGHT:
                return "dante_dx.png"
            else:
                return "dante_sx.png"
        return "dante.png"  # EN: Fallback
                            # IT: Fallback
    
    def draw_platform(self, x: int, y: int, width: int, height: int, 
                     platform_type: str = "normal", graphics_mode: str = "very_low", world_x: int = None):
        """
        EN: Draws a platform
        IT: Disegna una piattaforma
        """
        # EN: High/Very High Graphics (Procedural Textures)
        # IT: Grafica Alta/Molto Alta (Texture Procedurali)
        if graphics_mode == "high" or graphics_mode == "very_high":
            self._draw_platform_high(x, y, width, height, platform_type, world_x)
            
            # EN: Extra details for Very High
            # IT: Dettagli extra per la modalità Very High
            if graphics_mode == "very_high" and platform_type in ["brick", "solid_brick"]:
                # EN: Add a subtle glow or shine
                # IT: Aggiungi un bagliore o una lucentezza leggera
                self.draw.line([(x, y), (x + width, y)], fill=(255, 255, 255, 100), width=1)
            return

        # EN: Low/Very Low Graphics
        # IT: Grafica Bassa/Molto Bassa
        if platform_type == "cloud" and graphics_mode == "low":
            self._draw_cloud_procedural(x, y, width, height, graphics_mode, world_x)
            return
        if platform_type == "ground":
            color = GREEN
        elif platform_type == "brick":
            color = (205, 133, 63)
        elif platform_type == "solid_brick":
            color = (101, 67, 33)
        elif platform_type == "power_brick":
            color = (255, 165, 0)
        elif platform_type == "fire_brick":
            color = (255, 165, 0)
        elif platform_type == "pipe":
            color = GREEN
        elif platform_type == "cloud":
            color = WHITE
        elif platform_type == "flag":
            color = YELLOW
        else:
            color = BROWN
        
        # EN: Special rendering for clouds in Low mode
        # IT: Rendering speciale per le nuvole in modalità Low
        if platform_type == "cloud" and graphics_mode == "low":
            self._draw_cloud_procedural(x, y, width, height, graphics_mode, world_x)
            return

        self.draw_rectangle(x, y, width, height, color, BLACK)
        
        # EN: Details for Low mode
        # IT: Dettagli per modalità Low
        if graphics_mode == "low":
            if platform_type == "ground":
                # EN: Simple grass pattern
                # IT: Pattern erba semplice
                for i in range(x, x + width, 10):
                    self.draw.line([(i, y), (i + 5, y + 5)], fill=(0, 100, 0), width=1)
            elif platform_type in ["brick", "solid_brick", "power_brick", "fire_brick"]:
                # EN: Inner rectangle for 3D effect
                # IT: Rettangolo interno per effetto 3D
                self.draw_rectangle(x + 2, y + 2, width - 4, height - 4, color, None)
                self.draw.rectangle([x + 2, y + 2, x + width - 2, y + height - 2], outline=(0, 0, 0))

        # EN: Details for bricks (Very Low and Low)
        # IT: Dettagli per i mattoni (Very Low e Low)
        if platform_type in ["brick", "solid_brick", "power_brick", "fire_brick"] and width > 32:
            brick_width = 16
            brick_height = 8
            for bx in range(x, x + width, brick_width):
                for by in range(y, y + height, brick_height):
                    if bx + brick_width <= x + width and by + brick_height <= y + height:
                        self.draw_rectangle(bx, by, brick_width, brick_height, color, BLACK)
        
        # EN: Details for pipes
        # IT: Dettagli per i tubi
        elif platform_type == "pipe":
            inner_color = (0, 200, 0)
            self.draw_rectangle(x + 4, y, width - 8, height, inner_color, BLACK)
            self.draw_rectangle(x, y, width, 8, (100, 255, 100), BLACK)
            if graphics_mode == "low":
                 # EN: Highlight
                 # IT: Evidenziazione
                 self.draw.line([(x + 6, y + 8), (x + 6, y + height)], fill=(150, 255, 150), width=2)
        
        # EN: Details for clouds (very_low)
        # IT: Dettagli per le nuvole (very_low)
        elif platform_type == "cloud":
            cloud_color = (240, 248, 255)
            self.draw_rectangle(x, y, width, height, cloud_color, (200, 200, 200))
            for i in range(0, width, 20):
                if i + 10 < width:
                    self.draw_circle(x + i + 10, y + height//2, 8, WHITE)

    def _draw_platform_high(self, x: int, y: int, width: int, height: int, platform_type: str, world_x: int = None):
        """
        EN: Draws platforms with high quality procedural textures
        IT: Disegna piattaforme con texture procedurali di alta qualità
        """
        if platform_type == "ground":
            # EN: Textured grass
            # IT: Erba con texture
            texture = self.texture_cache.get_noise(width, height, (34, 139, 34), 30)
            self.image.paste(texture, (x, y))
            # EN: Top highlight
            # IT: Evidenziazione superiore
            self.draw.line([(x, y), (x + width, y)], fill=(50, 205, 50), width=2)
            
        elif platform_type == "brick":
            # EN: Beveled bricks
            # IT: Mattoni smussati (effetto bevel)
            base_color = (178, 34, 34) # EN: Firebrick
                                       # IT: Mattone refrattario (firebrick)
            self._draw_beveled_rect(x, y, width, height, base_color)
            
        elif platform_type == "solid_brick":
            # EN: Stone texture
            # IT: Texture di pietra
            texture = self.texture_cache.get_noise(width, height, (105, 105, 105), 40)
            self.image.paste(texture, (x, y))
            self.draw.rectangle([x, y, x+width, y+height], outline=(50, 50, 50))
            
        elif platform_type in ["power_brick", "fire_brick"]:
            # EN: Gold/Orange metallic look
            # IT: Aspetto metallico oro/arancione
            base_color = (255, 215, 0)
            self._draw_beveled_rect(x, y, width, height, base_color)
            # EN: Question mark or symbol
            # IT: Punto interrogativo o simbolo
            self.draw_text("?", x + width//2, y + height//2, (184, 134, 11), "medium", center=True)
            
        elif platform_type == "pipe":
            # EN: Gradient cylinder
            # IT: Cilindro con gradiente
            grad = self.texture_cache.get_gradient(width, height, (0, 100, 0), (50, 205, 50), 'horizontal')
            self.image.paste(grad, (x, y))
            # EN: Top rim
            # IT: Bordo superiore
            rim_height = 20
            rim_grad = self.texture_cache.get_gradient(width + 4, rim_height, (0, 120, 0), (60, 220, 60), 'horizontal')
            self.image.paste(rim_grad, (x - 2, y))
            self.draw.rectangle([x-2, y, x+width+2, y+rim_height], outline=(0, 50, 0))
            self.draw.rectangle([x, y+rim_height, x+width, y+height], outline=(0, 50, 0))
            
        elif platform_type == "cloud":
            self._draw_cloud_procedural(x, y, width, height, "high", world_x)
            
        elif platform_type == "flag":
            # EN: Flag pole
            # IT: Asta della bandiera
            self.draw.rectangle([x, y, x+4, y+height], fill=(192, 192, 192))
            # EN: Waving flag (triangle)
            # IT: Bandiera sventolante (triangolo)
            self.draw.polygon([(x+4, y), (x+30, y+15), (x+4, y+30)], fill=RED, outline=None)
            
        else:
            self.draw_rectangle(x, y, width, height, BROWN, BLACK)

    def _draw_beveled_rect(self, x, y, width, height, color):
        """
        EN: Draws a rectangle with bevel effect
        IT: Disegna un rettangolo con effetto smusso
        """
        r, g, b = color
        light_color = (min(255, r+50), min(255, g+50), min(255, b+50))
        dark_color = (max(0, r-50), max(0, g-50), max(0, b-50))
        
        # EN: Main body
        # IT: Corpo principale
        self.draw.rectangle([x, y, x+width, y+height], fill=color)
        
        # EN: Top and Left (Light)
        # IT: Alto e Sinistra (Luce)
        self.draw.polygon([(x, y), (x+width, y), (x+width-4, y+4), (x+4, y+4), (x+4, y+height-4), (x, y+height)], fill=light_color)
        
        # EN: Bottom and Right (Dark)
        # IT: Basso e Destra (Scuro)
        self.draw.polygon([(x+width, y+height), (x, y+height), (x+4, y+height-4), (x+width-4, y+height-4), (x+width-4, y+4), (x+width, y)], fill=dark_color)
        
        # EN: Border
        # IT: Bordo
        self.draw.rectangle([x, y, x+width, y+height], outline=dark_color)

    def _draw_cloud_procedural(self, x, y, width, height, graphics_mode, world_x):
        """
        EN: Draws a procedural cloud
        IT: Disegna una nuvola procedurale
        """
        import random
        # EN: Use a seed based on position to make clouds deterministic but varied
        # IT: Usa un seed basato sulla posizione per rendere le nuvole deterministiche ma varie
        seed_val = (world_x if world_x is not None else x) * y + width
        rng = random.Random(seed_val)
        
        base_color = (255, 255, 255)
        shadow_color = (220, 220, 230)
        
        density = 15 if graphics_mode == "high" or graphics_mode == "very_high" else 25 # Key difference for graphics mode
        
        if graphics_mode == "very_high":
            density = 10 # EN: Even denser for very high
                         # IT: Ancora più denso per valori molto alti
            shadow_color = (200, 200, 220) # EN: More contrast
                                           # IT: Maggiore contrasto
        num_puffs = width // density + 2
        
        # EN: Shadow layer
        # IT: Livello d'ombra
        for i in range(num_puffs):
            offset_x = rng.randint(-10, 10)
            offset_y = rng.randint(-5, 5)
            puff_size = rng.randint(20, 35)
            px = x + (i * density) + offset_x
            py = y + height // 2 + offset_y
            
            if px < x: px = x
            if px > x + width: px = x + width
            
            self.draw_circle(px, py + 5, puff_size, shadow_color)
        
        # EN: Main layer
        # IT: Livello principale
        rng = random.Random(seed_val)
        for i in range(num_puffs):
            offset_x = rng.randint(-10, 10)
            offset_y = rng.randint(-5, 5)
            puff_size = rng.randint(20, 35)
            px = x + (i * density) + offset_x
            py = y + height // 2 + offset_y
            
            if px < x: px = x
            if px > x + width: px = x + width
            
            self.draw_circle(px, py, puff_size, base_color)

    def _draw_sun_glow(self, x, y):
        """
        EN: Draws a glow effect around the sun
        IT: Disegna un effetto alone attorno al sole
        """
        # EN:
        # Draw concentric circles with decreasing opacity
        # Since we can't easily do alpha blending on the main image without converting,
        # we will use a stippling effect or just lighter colors.
        #
        # IT:
        # Disegna cerchi concentrici con opacità decrescente
        # Poiché non possiamo fare facilmente alpha blending sull'immagine principale senza convertire,
        # useremo un effetto stippling o solo colori più chiari.
        
        # EN: Simple approach: Draw large circles with very light blue/yellow
        # IT: Approccio semplice: Disegna grandi cerchi con blu/giallo molto chiaro
        
        colors = [
            (173, 216, 230), # LightBlue
            (135, 206, 250), # LightSkyBlue
            (255, 255, 224)  # LightYellow
        ]
        
        radii = [120, 90, 60]
        
        for radius, color in zip(radii, colors):
             self.draw_circle(x, y, radius, color)

    def _draw_birds(self):
        """
        EN: Draws distant birds using the Flock class
        IT: Disegna uccelli distanti usando la classe Flock
        """
        if not hasattr(self, 'flock'):
            self.flock = Flock(self.width)
        
        self.flock.draw(self.draw)

    def draw_powerup(self, x: int, y: int, width: int, height: int, powerup_type: str, graphics_mode: str = "very_low"):
        """
        EN: Draws a powerup
        IT: Disegna un powerup
        """
        # EN: High/Very High Graphics (Images - PNG Best Quality)
        # IT: Grafica Alta/Molto Alta (Immagini - PNG Migliore Qualità)
        if graphics_mode == "high" or graphics_mode == "very_high":
            # EN: Map powerup type to image file
            # IT: Mappa il tipo di powerup al file immagine
            image_filename = None
            if powerup_type == "green_mushroom":
                image_filename = "tommaso_d_aquino_summa_theologica.png"
            elif powerup_type == "fire_flower":
                image_filename = "brunetto_latini_tesoro.png"
            
            if image_filename:
                try:
                    import os
                    img_path = os.path.join(os.path.dirname(__file__), "img", image_filename)
                    if os.path.exists(img_path):
                        # EN: Load and resize the image
                        # IT: Carica e ridimensiona l'immagine
                        pil_image = Image.open(img_path)
                        
                        # EN: For "high" and "very_high" mode, enlarge the image
                        # IT: Per modalità "alta" e "molto alta", ingrandisci l'immagine
                        enhanced_width = int(width * 6)
                        enhanced_height = int(height * 6)
                        pil_image = pil_image.resize((enhanced_width, enhanced_height), Image.Resampling.LANCZOS if hasattr(Image, 'Resampling') else Image.LANCZOS)
                        
                        # EN: Convert to RGBA if necessary
                        # IT: Converti in RGBA se necessario
                        if pil_image.mode != 'RGBA':
                            pil_image = pil_image.convert('RGBA')
                        
                        # EN: Calculate offset to center the enlarged image
                        # IT: Calcola l'offset per centrare l'immagine ingrandita
                        offset_x = (enhanced_width - width) // 2
                        offset_y = (enhanced_height - height) // 2
                        
                        # EN: Paste onto the main image
                        # IT: Paste sull'immagine principale
                        self.image.paste(pil_image, (x - offset_x, y - offset_y), pil_image)
                        return
                except Exception as e:
                    print(f"Errore nel caricamento dell'immagine del power-up: {e}")
                    # EN: Fallback to vector graphics
                    # IT: Fallback alla grafica vettoriale

        # EN: Low/Very Low Graphics (Vector)
        # IT: Grafica Bassa/Molto Bassa (Vettoriale)
        if powerup_type == "green_mushroom":
            # EN: Low graphic mode or fallback: draw a green circle
            # IT: Modalità grafica bassa o fallback: disegna un cerchio verde
            center_x = x + width // 2
            center_y = y + height // 2
            radius = min(width, height) // 2
            self.draw_circle(center_x, center_y, radius, (0, 255, 0), (0, 200, 0))
            # EN: Adds a small highlight
            # IT: Aggiunge un piccolo highlight
            self.draw_circle(center_x - 2, center_y - 2, radius // 3, (150, 255, 150))
            
        elif powerup_type == "fire_flower":
            # EN: Low graphic mode or fallback: draw a blue dot
            # IT: Modalità grafica bassa o fallback: disegna un pallino blu
            center_x = x + width // 2
            center_y = y + height // 2
            radius = min(width, height) // 2
            self.draw_circle(center_x, center_y, radius, (0, 100, 255), (0, 50, 200))
            # EN: Adds a small highlight
            # IT: Aggiunge un piccolo highlight
            self.draw_circle(center_x - 2, center_y - 2, radius // 3, (150, 200, 255))
        
        else:
            # EN: Generic fallback
            # IT: Fallback generico
            self.draw_rectangle(x, y, width, height, (255, 215, 0))
        
    def draw_fireball(self, x: int, y: int, width: int, height: int, graphics_mode: str = "very_low"):
        """
        EN: Draws a fireball
        IT: Disegna una palla di fuoco
        """
        # EN: High/Very High Graphics (Images)
        # IT: Grafica Alta/Molto Alta (Immagini)
        if graphics_mode == "high" or graphics_mode == "very_high":
             # EN: Use image if available
             # EN: (Placeholder for future implementation)
             # IT: Usa immagine se disponibile
             # IT: (Segnaposto per implementazione futura)

             pass
        
        # EN: Vector fallback
        # IT: Fallback vettoriale
        self.draw_circle(x + width // 2, y + height // 2, width // 2, (255, 69, 0)) # Red-Orange
        self.draw_circle(x + width // 2, y + height // 2, width // 3, (255, 255, 0)) # Yellow center
    
    def draw_debug_info(self, player_x: int, player_y: int, player_state: str):
        """
        EN: Draw debug information
        IT: Disegna informazioni di debug
        """
        info_text = f"Posizione: ({player_x}, {player_y}) | Stato: {player_state}"
        self.draw_text(info_text, 10, 10, BLACK)
    
    def draw_instructions(self):
        """
        EN: Draw control instructions
        IT: Disegna le istruzioni di controllo
        """
        instructions = [
            "Controlli:",
            "Frecce: Movimento",
            "Ctrl + Frecce: Corsa",
            "Spazio: Fuoco",
            "ESC: Uscita"
        ]
        
        for i, instruction in enumerate(instructions):
            self.draw_text(instruction, 10, 50 + i * 20, BLACK, 'small')
    
    def update_display(self):
        """
        EN: Update the display with the current image
        IT: Aggiorna il display con l'immagine corrente
        """
        photo = ImageTk.PhotoImage(self.image)
        self.canvas.create_image(0, 0, anchor=tk.NW, image=photo)
        self.canvas.image = photo
        self.root.update()
    
    def handle_events(self):
        """
        EN: Handle window events
        IT: Gestisce gli eventi della finestra
        """
        try:
            self.root.update_idletasks()
            return True
        except tk.TclError:
            return False
    
    def bind_key_events(self, key_handler):
        """
        EN: Bind keyboard events to a handler
        IT: Collega gli eventi della tastiera a un gestore
        """
        self.root.bind('<KeyPress>', key_handler)
        self.root.bind('<KeyRelease>', key_handler)
        self.root.focus_set()
    
    def close(self):
        """
        EN: Close the window
        IT: Chiude la finestra
        """
        try:
            self.root.destroy()
        except:
            pass
    
    def draw_particle(self, x: int, y: int, size: float, color: Tuple[int, int, int]):
        """
        EN: Draws a particle
        IT: Disegna una particella
        """
        self.draw_rectangle(int(x), int(y), int(size), int(size), color)

    def get_window_size(self) -> Tuple[int, int]:
        """
        EN: Return the window dimensions
        IT: Restituisce le dimensioni della finestra
        """
        return self.width, self.height