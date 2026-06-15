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

class MenuItem:
    def __init__(self, text, action=None, font=("Arial", 20), color="white", selected_color="yellow"):
        self.text = text
        self.action = action
        self.font = font
        self.color = color
        self.selected_color = selected_color
        self.canvas_item = None
        self.is_selected = False
        self.x = 0
        self.y = 0
        
    def create_on_canvas(self, canvas, x, y, anchor="w", tag=None):
        """
        EN: Create the menu item on the canvas
        IT: Crea l'elemento del menu sul canvas
        """
        self.x = x
        self.y = y
        color = self.selected_color if self.is_selected else self.color
        
        self.canvas_item = canvas.create_text(
            x, y, text=self.text, font=self.font,
            fill=color, anchor=anchor, tags=tag
        )
        return self.canvas_item
    
    def set_selected(self, selected, canvas=None):
        """
        EN: Set the selection state of the item
        IT: Imposta lo stato di selezione dell'elemento
        """
        self.is_selected = selected
        if canvas and self.canvas_item:
            color = self.selected_color if selected else self.color
            canvas.itemconfig(self.canvas_item, fill=color)
    
    def execute_action(self, *args, **kwargs):
        """
        EN: Execute the action associated with the menu item
        IT: Esegue l'azione associata all'elemento del menu
        """
        if self.action:
            return self.action(*args, **kwargs)
    
    def bind_events(self, canvas, hover_callback=None, click_callback=None, index=None):
        """
        EN: Bind mouse events to the menu item
        IT: Associa gli eventi del mouse all'elemento del menu
        """
        if self.canvas_item:
            if hover_callback:
                canvas.tag_bind(self.canvas_item, "<Enter>", 
                               lambda e: hover_callback(index if index is not None else self))
            if click_callback:
                canvas.tag_bind(self.canvas_item, "<Button-1>", 
                               lambda e: click_callback(index if index is not None else self))
    
    def update_position(self, canvas, x, y):
        """
        EN: Update the position of the item on the canvas
        IT: Aggiorna la posizione dell'elemento sul canvas
        """
        if self.canvas_item:
            self.x = x
            self.y = y
            canvas.coords(self.canvas_item, x, y)