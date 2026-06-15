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
Main entry point of the game.

Controls:
- Left/Right arrows: Movement
- Up arrow: Jump
- Ctrl + arrows: Run
- Space: Fire (if available)
- ESC: Exit


IT:
Entry Point principale del gioco.

Controlli:
- Frecce sinistra/destra: Movimento
- Freccia su: Salto
- Ctrl + frecce: Corsa
- Spazio: Fuoco (se disponibile)
- ESC: Uscita
"""

import sys
import os
from pathlib import Path

# EN: Adds the current directory to the path to import modules
# IT: Aggiunge la directory corrente al path per importare i moduli
sys.path.insert(0, str(Path(__file__).parent))

try:
    from game import Game
    from constants import *
except ImportError as e:
    print(f"Errore nell'importazione dei moduli: {e}")
    print("Assicurati che tutti i file del gioco siano presenti nella directory.")
    sys.exit(1)

def print_welcome():
    """
    EN: Prints the welcome message
    IT: Stampa il messaggio di benvenuto
    """
    print("="*60)
    print("    DANTE & VIRGILIO")
    print("="*60)
    print()
    print("Controlli:")
    print("• Frecce ← →: Movimento orizzontale")
    print("• Freccia ↑: Salto")
    print("• Ctrl + Frecce: Modalità corsa")
    print("• Spazio: Spara palle di fuoco (modalità Fire)")
    print("• ESC: Uscita dal gioco")
    print()
    print("Obiettivo:")
    print("• Muoviti attraverso il livello evitando i pericoli")
    print("• Raccogli monete e power-up")
    print("• Raggiungi la fine del livello")
    print()
    print("Modalità del giocatore:")
    print("• SMALL: Dante piccolo (vulnerabile)")
    print("• LARGE: Dante grande (può sopravvivere ad un primo danno e avere maggiore slancio nei salti)")
    print("• FIRE: Dante fuoco (può sparare palle di fuoco)")
    print()
    print("Premi INVIO per iniziare o Ctrl+C per uscire...")
    print("="*60)

def check_dependencies():
    """
    EN: Checks that all dependencies are installed
    IT: Controlla che tutte le dipendenze siano installate
    """
    missing_modules = []
    
    try:
        from PIL import Image, ImageDraw, ImageFont, ImageTk
    except ImportError:
        missing_modules.append("Pillow")
    
    try:
        import tkinter as tk
    except ImportError:
        missing_modules.append("tkinter")
    
    if missing_modules:
        print("ERRORE: Moduli mancanti!")
        print(f"Installa i seguenti moduli: {', '.join(missing_modules)}")
        print("\nPer installare Pillow:")
        print("pip install Pillow")
        print("\nTkinter dovrebbe essere incluso con Python.")
        return False
    
    return True

def check_files():
    """
    EN: Checks that all required files are present
    IT: Controlla che tutti i file necessari siano presenti
    """
    required_files = [
        'constants.py',
        'renderer.py', 
        'input_handler.py',
        'platform.py',
        'player.py',
        'game.py'
    ]
    
    missing_files = []
    current_dir = Path(__file__).parent
    
    for file in required_files:
        if not (current_dir / file).exists():
            missing_files.append(file)
    
    if missing_files:
        print("ERRORE: File mancanti!")
        print(f"I seguenti file sono necessari: {', '.join(missing_files)}")
        return False
    
    return True

def main():
    """
    EN: Main function
    IT: Funzione principale
    """
    try:
        # EN: Checks dependencies and files
        # IT: Controlla dipendenze e file
        if not check_dependencies():
            return 1
        
        if not check_files():
            return 1
        
        # EN: Create the main Tkinter window
        # IT: Crea la finestra principale Tkinter
        import tkinter as tk
        root = tk.Tk()
        
        # EN: Create and start the game
        # IT: Crea e avvia il gioco
        game = Game(root)
        game.game_loop()  # EN: Start the main game loop
                          # IT: Avvia il loop principale del gioco
        
        # EN: Start the main Tkinter loop
        # IT: Avvia il loop principale di Tkinter
        root.mainloop()
        
        return 0
        
    except KeyboardInterrupt:
        print("\nGioco interrotto dall'utente.")
        return 0
    except Exception as e:
        print(f"\nErrore critico durante l'esecuzione: {e}")
        print("\nDettagli dell'errore:")
        import traceback
        traceback.print_exc()
        return 1

def debug_mode():
    """
    EN: Debug mode for developers
    IT: Modalità debug per sviluppatori
    """
    print("=== MODALITÀ DEBUG ===")
    print("Informazioni sul sistema:")
    print(f"Python: {sys.version}")
    print(f"Directory di lavoro: {os.getcwd()}")
    print(f"Path del script: {Path(__file__).parent}")
    print()
    
    # EN: Test imports
    # IT: Test importazioni
    print("Test importazioni:")
    modules_to_test = [
        ('constants', 'constants'),
        ('renderer', 'renderer'), 
        ('input_handler', 'input_handler'),
        ('platform', 'platform'),
        ('player', 'player'),
        ('game', 'game'),
        ('PIL', 'Pillow'),
        ('tkinter', 'tkinter')
    ]
    
    for module_name, display_name in modules_to_test:
        try:
            __import__(module_name)
            print(f"✓ {display_name}")
        except ImportError as e:
            print(f"✗ {display_name}: {e}")
    
    print()
    print("Avvio del gioco in modalità debug...")
    
    try:
        game = Game()
        game.run()
    except Exception as e:
        print(f"Errore in modalità debug: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    # EN: Checks if debug mode has been requested
    # IT: Controlla se è stata richiesta la modalità debug
    if len(sys.argv) > 1 and sys.argv[1] == "--debug":
        debug_mode()
    else:
        exit_code = main()
        sys.exit(exit_code)