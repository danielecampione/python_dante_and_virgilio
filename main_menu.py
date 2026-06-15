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

import tkinter as tk
from menu_item import MenuItem
from i18n import i18n, _

class MainMenu:
    def __init__(self, canvas, root, game_instance):
        self.canvas = canvas
        self.root = root
        self.game = game_instance
        self.menu_items = []
        self.selected_option = 0
        self.cursor = None
        
        # EN: Definition of the menu options
        # IT: Definizione delle opzioni del menu
        self.menu_options = [
            MenuItem(_("start_game"), self.start_game),
            MenuItem(_("instructions"), self.show_instructions),
            MenuItem(_("graphics_options"), self.show_graphics_options),
            MenuItem(_("language"), self.show_language_menu),
            MenuItem(_("exit"), self.exit_game)
        ]
    
    def show(self):
        """
        EN: Displays the main menu
        IT: Mostra il menu principale
        """

        # EN: Clear everything
        # IT: Cancella tutto
        self.canvas.delete("all")
        self.game.draw_gradient_background()

        # EN: Game title with elegant font
        # IT: Titolo del gioco con font elegante
        self.canvas.create_text(
            400, 150, text=_("game_title"), font=("Times New Roman", 36, "bold"), fill="gold"
        )
        
        # EN: Subtitle
        # IT: Sottotitolo
        self.canvas.create_text(
            400, 200, text=_("divine_comedy_subtitle"), font=("Times New Roman", 16, "italic"), fill="lightgray"
        )
        
        # EN: Support text with link
        # IT: Testo di supporto con link
        support_text_id = self.canvas.create_text(
            400, 230, text=_("support_text"), font=("Times New Roman", 12), fill="lightgray"
        )
        
        # EN: Bind the click to open the browser (if possible)
        # IT: Bind del click per aprire il browser (se possibile)
        self.canvas.tag_bind(support_text_id, "<Button-1>", self.open_support_link)
        
        # EN: Positions of the menu options
        # IT: Posizioni delle opzioni di menu
        menu_y_start = 280
        menu_y_gap = 48
        
        # EN: Cursor to indicate the selected option
        # IT: Cursore per indicare l'opzione selezionata
        self.cursor = self.canvas.create_text(
            280, menu_y_start + self.selected_option * menu_y_gap, text="➤", font=("Arial", 20),
            fill="gold", anchor="e"
        )
        
        # EN: Update the menu options with the current translations
        # IT: Aggiorna le opzioni del menu con le traduzioni correnti
        self.update_menu_options()
        
        # EN: Create the menu options
        # IT: Crea le opzioni del menu
        self.menu_items = []
        for index, menu_option in enumerate(self.menu_options):
            item_id = menu_option.create_on_canvas(
                self.canvas, 290, menu_y_start + index * menu_y_gap, 
                anchor="w", tag=f"menu_option_{index}"
            )
            self.menu_items.append(item_id)
            
            # EN: Bind mouse events for each option
            # IT: Associa gli eventi del mouse per ogni opzione
            menu_option.bind_events(
                self.canvas, 
                hover_callback=self.menu_hover,
                click_callback=self.menu_click,
                index=index
            )
        
        # EN: Control instructions
        # IT: Istruzioni di controllo
        self.canvas.create_text(
            400, 500, text=_("use_arrows_navigate"), 
            font=("Arial", 14), fill="lightgray"
        )
        
        # EN: Key bindings for the menu
        # IT: Associazione dei tasti per il menu
        self.root.bind("<Up>", self.menu_up)
        self.root.bind("<Down>", self.menu_down)
        self.root.bind("<Return>", self.menu_select)
        self.root.bind("<Escape>", self.back_to_main_menu)

    def hide(self):
        """
        EN: Hides the main menu
        IT: Nasconde il menu principale
        """
        self.canvas.delete("all")
        self.root.unbind("<Up>")
        self.root.unbind("<Down>")
        self.root.unbind("<Return>")
        self.root.unbind("<Escape>")
    
    def draw_gradient_background(self):
        """
        EN: Draws a gradient background for the menu
        IT: Disegna uno sfondo sfumato per il menu
        """
        # EN: Gradient background from dark blue to black
        # IT: Sfondo sfumato dal blu scuro al nero
        for i in range(600):
            color_value = int(20 - (i / 600) * 20)
            color = f"#{color_value:02x}{color_value:02x}{min(40, color_value + 20):02x}"
            self.canvas.create_line(0, i, 800, i, fill=color, width=1)
    
    def menu_up(self, event):
        """
        EN: Navigate up in the menu
        IT: Naviga verso l'alto nel menu
        """
        if not self.game.running or self.game.game_state != "MENU":
            return
        self.selected_option = (self.selected_option - 1) % len(self.menu_options)
        self.update_menu_selection()
    
    def menu_down(self, event):
        """
        EN: Navigate down in the menu
        IT: Naviga verso il basso nel menu
        """
        if not self.game.running or self.game.game_state != "MENU":
            return
        self.selected_option = (self.selected_option + 1) % len(self.menu_options)
        self.update_menu_selection()
    
    def update_menu_selection(self):
        """
        EN: Update the cursor position
        IT: Aggiorna la posizione del cursore
        """
        menu_y_start = 280
        menu_y_gap = 48
        self.canvas.coords(
            self.cursor, 280, menu_y_start + self.selected_option * menu_y_gap
        )
    
    def menu_select(self, event):
        """
        EN: Select the current option
        IT: Seleziona l'opzione corrente
        """

        if not self.game.running or self.game.game_state != "MENU":
            return
        self.execute_menu_option(self.selected_option)
    
    def menu_hover(self, index):
        """
        EN: Handles mouse hover on an option
        IT: Gestisce l'hover del mouse su un'opzione
        """
        if not self.game.running or self.game.game_state != "MENU":
            return
        self.selected_option = index
        self.update_menu_selection()
    
    def menu_click(self, index):
        """
        EN: Handles mouse click on an option
        IT: Gestisce il clic del mouse su un'opzione
        """
        if not self.game.running or self.game.game_state != "MENU":
            return
        self.execute_menu_option(index)
    
    def execute_menu_option(self, index):
        """
        EN: Executes the action of the selected option
        IT: Esegue l'azione dell'opzione selezionata
        """
        if 0 <= index < len(self.menu_options):
            self.menu_options[index].execute_action()
    
    def back_to_main_menu(self, event=None):
        """
        EN: Return to the main menu
        IT: Torna al menu principale
        """
        # EN: Removes all event bindings
        # IT: Rimuove tutti i binding degli eventi
        try:
            self.root.unbind("<Up>")
            self.root.unbind("<Down>")
            self.root.unbind("<Return>")
            self.root.unbind("<Escape>")
        except:
            pass
        
        # EN: Show the main menu
        # IT: Mostra il menu principale
        self.game.game_state = "MENU"
        self.show()
    
    def start_game(self):
        """
        EN: Start the game
        IT: Avvia il gioco
        """
        self.hide()  # EN: Unbind menu keys before starting
                     # IT: Rimuovere il binding dei tasti del menu prima di iniziare

        self.game.start_game()
    
    def show_instructions(self):
        """
        EN: Show the game instructions
        IT: Mostra le istruzioni del gioco
        """
        self.canvas.delete("all")
        self.game.draw_gradient_background()
        
        # EN: Title
        # IT: Titolo
        self.canvas.create_text(
            400, 80, text=_("instructions_title"), font=("Arial", 32, "bold"), fill="gold"
        )
        
        # EN: Instructions content
        # IT: Contenuto delle istruzioni
        instructions = [
            _("game_objective"),
            _("game_objective_text"),
            "",
            _("controls"),
            _("control_left"),
            _("control_right"),
            _("control_up"),
            _("control_run"),
            _("control_fire"),
            _("control_r"),
            "",
            _("powerups"),
            _("powerups_text"),
            "",
            _("good_luck")
        ]
        
        y_pos = 140
        for line in instructions:
            if line:
                font_size = 18 if line in [_("game_objective"), _("controls"), _("powerups")] else 14
                font_weight = "bold" if line in [_("game_objective"), _("controls"), _("powerups")] else "normal"
                self.canvas.create_text(
                    400, y_pos, text=line, font=("Arial", font_size, font_weight), 
                    fill="white", justify="center"
                )
            y_pos += 25
        
        # EN: Instructions to go back
        # IT: Istruzioni per tornare
        self.canvas.create_text(
            400, 550, text=_("back_to_menu"), font=("Arial", 16), fill="yellow"
        )
        
        # EN: Bind the Esc key
        # IT: Associa il tasto Esc
        self.root.bind("<Escape>", self.back_to_main_menu)
    
    def show_graphics_options(self):
        """
        EN: Show the graphics options menu
        IT: Mostra il menu delle opzioni grafiche
        """
        if hasattr(self.game, 'graphics_options_menu'):
            self.game.graphics_options_menu.show()
        else:
            # EN: Fallback if the graphics options menu is not available
            # IT: Fallback se il menu delle opzioni grafiche non è disponibile
            self.back_to_main_menu()
    
    def show_language_menu(self):
        """
        EN: Show the language selection menu
        IT: Mostra il menu di selezione della lingua
        """
        self.canvas.delete("all")
        self.game.draw_gradient_background()
        
        # EN: Title
        # IT: Titolo
        self.canvas.create_text(
            400, 150, text=_("language_selection"), font=("Arial", 36, "bold"), fill="gold"
        )
        
        # EN: Language options
        # IT: Opzioni di lingua
        self.languages = [
            ("it", _("italian")),
            ("en", _("english"))
        ]
        
        # EN: Initialize the current selection based on the current language
        # IT: Inizializza la selezione corrente basandosi sulla lingua attuale
        current_lang = i18n.get_current_language()
        self.language_selected_option = 0
        for i, (code, name) in enumerate(self.languages):
            if code == current_lang:
                self.language_selected_option = i
                break
        
        y_start = 250
        
        # EN: Cursor to indicate the selected option
        # IT: Cursore per indicare l'opzione selezionata
        self.language_cursor = self.canvas.create_text(
            320, y_start + self.language_selected_option * 50, text="➤", font=("Arial", 20),
            fill="gold", anchor="e"
        )
        
        for i, (code, name) in enumerate(self.languages):
            color = "gold" if i == self.language_selected_option else "white"
            font_weight = "bold" if i == self.language_selected_option else "normal"
            self.canvas.create_text(
                330, y_start + i * 50, text=name, font=("Arial", 24, font_weight),
                fill=color, tags=f"lang_option_{i}", anchor="w"
            )
            
            # EN: Bind click events
            # IT: Associa eventi di clic
            self.canvas.tag_bind(f"lang_option_{i}", "<Button-1>", 
                               lambda e, lang_code=code: self.set_language(lang_code))
            self.canvas.tag_bind(f"lang_option_{i}", "<Enter>", 
                               lambda e, idx=i: self.language_hover(idx))
            self.canvas.tag_bind(f"lang_option_{i}", "<Leave>", 
                               lambda e: self.update_language_colors())
        
        # EN: Instructions to go back
        # IT: Istruzioni per tornare
        self.canvas.create_text(
            400, 450, text=_("back_to_menu"), font=("Arial", 16), fill="yellow"
        )
        
        # EN: Control instructions
        # IT: Istruzioni di controllo
        self.canvas.create_text(
            400, 400, text=_("use_arrows_navigate"), 
            font=("Arial", 14), fill="lightgray"
        )
        
        # EN: Bind the keys
        # IT: Associa i tasti
        self.root.bind("<Escape>", self.back_to_main_menu)
        self.root.bind("<Up>", self.language_menu_up)
        self.root.bind("<Down>", self.language_menu_down)
        self.root.bind("<Return>", self.language_menu_select)
    
    def set_language(self, language_code):
        """
        EN: Set the language and update the menu
        IT: Imposta la lingua e aggiorna il menu
        """
        i18n.set_language(language_code)
        self.update_menu_options()
        self.back_to_main_menu()
    
    def language_menu_up(self, event=None):
        """
        EN: Move the selection up in the language menu
        IT: Sposta la selezione verso l'alto nel menu lingue
        """
        if hasattr(self, 'language_selected_option'):
            self.language_selected_option = (self.language_selected_option - 1) % len(self.languages)
            self.update_language_selection_display()
    
    def language_menu_down(self, event=None):
        """
        EN: Move the selection down in the language menu
        IT: Sposta la selezione verso il basso nel menu lingue
        """
        if hasattr(self, 'language_selected_option'):
            self.language_selected_option = (self.language_selected_option + 1) % len(self.languages)
            self.update_language_selection_display()
    
    def language_menu_select(self, event=None):
        """
        EN: Select the current option in the language menu
        IT: Seleziona l'opzione corrente nel menu lingue
        """
        if hasattr(self, 'language_selected_option') and hasattr(self, 'languages'):
            selected_lang_code = self.languages[self.language_selected_option][0]
            self.set_language(selected_lang_code)
    
    def language_hover(self, idx):
        """
        EN: Handle mouse hover on language options
        IT: Gestisce l'hover del mouse sulle opzioni di lingua
        """
        self.language_selected_option = idx
        self.update_language_selection_display()
    
    def update_language_selection_display(self):
        """
        EN: Update the display of the selection in the language menu
        IT: Aggiorna la visualizzazione della selezione nel menu lingue
        """
        if hasattr(self, 'language_cursor'):
            # EN: Update the cursor position
            # IT: Aggiorna la posizione del cursore
            y_start = 250
            self.canvas.coords(self.language_cursor, 320, y_start + self.language_selected_option * 50)
            
            # EN: Update colors - remove bold for hover/navigation
            # IT: Aggiorna i colori - rimuove il grassetto per hover/navigazione
            current_lang = i18n.get_current_language()
            for i, (code, name) in enumerate(self.languages):
                if i == self.language_selected_option:
                    # EN: Gold color only for the selection, bold only for the active language
                    # IT: Solo colore oro per la selezione, grassetto solo per lingua attiva
                    font_weight = "bold" if code == current_lang else "normal"
                    self.canvas.itemconfig(f"lang_option_{i}", fill="gold", font=("Arial", 24, font_weight))
                else:
                    # EN: Bold only for the active language
                    # IT: Grassetto solo per la lingua attiva
                    font_weight = "bold" if code == current_lang else "normal"
                    self.canvas.itemconfig(f"lang_option_{i}", fill="white", font=("Arial", 24, font_weight))
    
    def update_language_colors(self):
        """
        EN: Update the colors of the language options
        IT: Aggiorna i colori delle opzioni di lingua
        """
        if hasattr(self, 'language_selected_option') and hasattr(self, 'languages'):
            for i, (code, name) in enumerate(self.languages):
                if i == self.language_selected_option:
                    self.canvas.itemconfig(f"lang_option_{i}", fill="gold")
                else:
                    self.canvas.itemconfig(f"lang_option_{i}", fill="white")
        else:
            # EN: Fallback for compatibility
            # IT: Fallback per compatibilità
            current_lang = i18n.get_current_language()
            for i, (code, name) in enumerate([("it", _("italian")), ("en", _("english"))]):
                color = "yellow" if code == current_lang else "white"
                self.canvas.itemconfig(f"lang_option_{i}", fill=color)
    
    def update_menu_options(self):
        """
        EN: Update the menu options with the current translations
        IT: Aggiorna le opzioni del menu con le traduzioni correnti
        """
        self.menu_options = [
            MenuItem(_("start_game"), self.start_game),
            MenuItem(_("instructions"), self.show_instructions),
            MenuItem(_("graphics_options"), self.show_graphics_options),
            MenuItem(_("language"), self.show_language_menu),
            MenuItem(_("exit"), self.exit_game)
        ]
    
    def exit_game(self):
        """
        EN: Exit the game
        IT: Esce dal gioco
        """
        self.game.exit_game()
    
    def open_support_link(self, event=None):
        """
        EN: Open the support link in the default browser
        IT: Apre il link di supporto nel browser predefinito
        """
        import webbrowser
        try:
            webbrowser.open("https://buymeacoffee.com/daniele.campione")
        except Exception:
            # EN: If the Web browser cannot be opened, the text remains visible anyway
            # IT: Se non è possibile aprire il browser Web, il testo rimane comunque visibile
            pass