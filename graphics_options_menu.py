import tkinter as tk
from i18n import i18n, _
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

class GraphicsOptionsMenu:
    def __init__(self, canvas, root, game_instance):
        self.canvas = canvas
        self.root = root
        self.game = game_instance
        self.selected_option = 0  # EN: Currently selected option (0=very_low, 1=low, 2=high, 3=very_high)
                                  # IT: Opzione attualmente selezionata (0=very_low, 1=low, 2=high, 3=very_high)

        
        self.detail_options = [_("very_low"), _("low"), _("high"), _("very_high")]
        self.detail_descriptions = [
            _("vector_simple"),
            _("vector_enhanced"), 
            _("png_quality"),
            _("aaa_quality")
        ]
    
    def show(self):
        """
        EN: Show the graphics options screen
        IT: Mostra la schermata delle opzioni grafiche
        """
        self.canvas.delete("all")
        self.game.draw_gradient_background()
        
        # EN: Title
        # IT: Titolo
        self.canvas.create_text(
            400, 120, text=_("graphics_options_title"), font=("Times New Roman", 36, "bold"), fill="gold"
        )
        
        # EN: Explanatory subtitle
        # IT: Sottotitolo esplicativo
        self.canvas.create_text(
            400, 170, text=_("select_graphics_quality"), 
            font=("Arial", 16, "italic"), fill="lightgray"
        )
        
        detail_y_start = 250
        detail_y_gap = 80
        
        for index, (option, description) in enumerate(zip(self.detail_options, self.detail_descriptions)):
            selected = (index == self.selected_option)
            color = "gold" if selected else "white"
            font_weight = "bold" if selected else "normal"
            
            self.canvas.create_text(
                400, detail_y_start + index * detail_y_gap, text=option, 
                font=("Arial", 24, font_weight), fill=color, tags=f"detail_option_{index}"
            )
            
            # EN: Option description
            # IT: Descrizione dell'opzione
            desc_color = "yellow" if selected else "lightgray"
            self.canvas.create_text(
                400, detail_y_start + index * detail_y_gap + 25, text=description,
                font=("Arial", 12), fill=desc_color, tags=f"detail_desc_{index}"
            )
            
            # EN: Bind click events
            # IT: Associa eventi di click
            self.canvas.tag_bind(f"detail_option_{index}", "<Button-1>", 
                               lambda e, idx=index: self.set_graphics_detail(idx))
            self.canvas.tag_bind(f"detail_option_{index}", "<Enter>", 
                               lambda e, idx=index: self.graphics_hover(idx))
            self.canvas.tag_bind(f"detail_option_{index}", "<Leave>", 
                               lambda e, idx=index: self.update_detail_colors())
            
            # EN: Bind events also to the description
            # IT: Associa eventi anche alla descrizione
            self.canvas.tag_bind(f"detail_desc_{index}", "<Button-1>", 
                               lambda e, idx=index: self.set_graphics_detail(idx))
            self.canvas.tag_bind(f"detail_desc_{index}", "<Enter>", 
                               lambda e, idx=index: self.graphics_hover(idx))
            self.canvas.tag_bind(f"detail_desc_{index}", "<Leave>", 
                               lambda e, idx=index: self.update_detail_colors())
        
        # EN: Informative note
        # IT: Nota informativa
        self.canvas.create_text(
            400, 560, text=_("changes_next_start"),
            font=("Arial", 14, "italic"), fill="orange"
        )
        
        # EN: Instructions to return to the menu
        # IT: Istruzioni per tornare al menu
        self.canvas.create_text(
            400, 590, text=_("back_to_menu"), font=("Arial", 16), fill="yellow"
        )
        
        # EN: Key binding
        # IT: Associazione dei tasti
        self.root.bind("<Escape>", self.back_to_main_menu)
        self.root.bind("<Up>", self.menu_up)
        self.root.bind("<Down>", self.menu_down)
        self.root.bind("<Return>", self.menu_select)
        
        self.initialize_selection()
        self.update_selection_display()

    def initialize_selection(self):
        if self.game.graphics_mode == "very_low":
            self.selected_option = 0
        elif self.game.graphics_mode == "low":
            self.selected_option = 1
        elif self.game.graphics_mode == "high":
            self.selected_option = 2
        elif self.game.graphics_mode == "very_high":
            self.selected_option = 3

    def menu_up(self, event=None):
        self.selected_option = (self.selected_option - 1) % 4
        self.update_selection_display()

    def menu_down(self, event=None):
        self.selected_option = (self.selected_option + 1) % 4
        self.update_selection_display()

    def menu_select(self, event=None):
        self.set_graphics_detail(self.selected_option)

    def graphics_hover(self, index):
        self.selected_option = index
        self.update_selection_display()

    def update_selection_display(self):
        detail_y_start = 250
        detail_y_gap = 80
        
        self.canvas.delete("cursor")
        
        for i in range(4):
            if i == self.selected_option:
                self.canvas.itemconfig(f"detail_option_{i}", fill="gold", font=("Arial", 24, "bold"))
                self.canvas.itemconfig(f"detail_desc_{i}", fill="yellow")
                
                arrow_x = 250 if i == 0 else 290
                self.canvas.create_text(
                    arrow_x, detail_y_start + i * detail_y_gap, text="➤", 
                    font=("Arial", 20), fill="gold", tags="cursor"
                )
            else:
                self.canvas.itemconfig(f"detail_option_{i}", fill="white", font=("Arial", 24, "normal"))
                self.canvas.itemconfig(f"detail_desc_{i}", fill="lightgray")

    def update_detail_colors(self):
        self.update_selection_display()

    def set_graphics_detail(self, index):
        if index == 0:
            self.game.graphics_mode = "very_low"
        elif index == 1:
            self.game.graphics_mode = "low"
        elif index == 2:
            self.game.graphics_mode = "high"
        elif index == 3:
            self.game.graphics_mode = "very_high"
        self.save_graphics_preference()
        self.update_selection_display()

    def save_graphics_preference(self):
        try:
            import json
            preference = {'graphics_mode': self.game.graphics_mode}
            with open('graphics_preference.json', 'w', encoding='utf-8') as f:
                json.dump(preference, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Errore nel salvare la preferenza grafica: {e}")
    
    def load_graphics_preference(self):
        try:
            import json
            import os
            if os.path.exists('graphics_preference.json'):
                with open('graphics_preference.json', 'r', encoding='utf-8') as f:
                    preference = json.load(f)
                    mode = preference.get('graphics_mode', 'very_low')
                    if mode in ["very_low", "low", "high", "very_high"]:
                        self.game.graphics_mode = mode
        except Exception as e:
            print(f"Errore nel caricare la preferenza grafica: {e}")

    def back_to_main_menu(self, event=None):
        if hasattr(self.game, 'main_menu'):
            self.game.main_menu.show()
        else:
            self.game.show_main_menu()