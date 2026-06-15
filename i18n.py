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

import json
import os

class I18n:
    def __init__(self):
        self.current_language = 'it'  # EN: Default language: Italian
                                      # IT: Lingua predefinita: italiano
        self.translations = {
            'it': {
                # EN: Main menu
                # IT: Menu principale
                'game_title': '★ DANTE & VIRGILIO ★',
                'start_game': 'Inizia Partita',
                'instructions': 'Istruzioni',
                'commands': 'Comandi',
                'graphics_options': 'Opzioni Grafiche',
                'language': 'Lingua',
                'exit': 'Esci',
                
                # EN: Instructions menu
                # IT: Menu istruzioni
                'instructions_title': 'Benvenuto in Dante & Virgilio!',
                'game_objective': 'Obiettivo del Gioco:',
                'game_objective_text': 'Guida Dante attraverso i livelli della Divina Commedia.',
                'controls': 'Controlli:',
                'control_left': ' - Freccia Sinistra: Muovi Dante a sinistra',
                'control_right': ' - Freccia Destra: Muovi Dante a destra',
                'control_up': ' - Freccia Su: Salta',
                'control_run': ' - Ctrl + Frecce: Corri',
                'control_fire': ' - Spazio: Spara palle di fuoco (se disponibile)',
                'control_r': ' - R: Mostra/Nascondi pannello informazioni',
                'powerups': 'Power-up:',
                'powerups_text': 'Raccogli monete e power-up per migliorare le tue abilità.',
                'good_luck': 'Buona fortuna nel tuo viaggio!',
                'back_to_menu': 'Premi Esc per tornare al Menu',
                
                # EN: Commands menu
                # IT: Menu comandi
                'commands_settings': 'Impostazioni Comandi',
                
                # EN: Graphics options menu
                # IT: Menu opzioni grafiche
                'graphics_options_title': 'Opzioni Grafiche',
                'very_low': 'Molto Bassa',
                'low': 'Bassa',
                'high': 'Alta',
                'very_high': 'Molto Alta',
                'graphics_desc': 'Molto Bassa: Grafica vettoriale semplice (prestazioni migliori)\nBassa: Grafica vettoriale migliorata (bilanciata)\nAlta: Immagini PNG (alta qualità)\nMolto Alta: Grafica AAA e immagini PNG (qualità migliore)',
                
                # EN: Language menu
                # IT: Menu lingua
                'language_selection': 'Selezione Lingua',
                'english': 'English',
                'italian': 'Italiano',
                
                # EN: Game
                # IT: Gioco
                'score': 'Punteggio',
                'lives': 'Vite',
                'time': 'Tempo',
                'coins': 'Monete',
                'final_score': 'Punteggio Finale',
                'game_over': 'GAME OVER',
                'you_win': 'VITTORIA!',
                'paused': 'IN PAUSA',
                'pause_instruction': 'Premi P per riprendere',
                'level_complete': 'Livello Completato!',
                
                # EN: Power-ups
                # IT: Potenziamenti (Power-ups)
                'fire_mode': 'Modalità Fuoco!',
                'speed_boost': 'Velocità Aumentata!',
                'extra_life': 'Vita Extra!',
                'power_up': 'Power-up!',
                
                # EN: Support
                # IT: Supporto
                'support_text': 'Offrimi un caffè per supportare il mio lavoro: https://buymeacoffee.com/daniele.campione',
                
                # EN: Game over and victory messages
                # IT: Messaggi di game over e vittoria
                'dante_fallen': 'DANTE È CADUTO!',
                'press_esc_menu': 'Premi ESC per tornare al menu principale',
                'final_score_text': 'Punteggio finale',
                'coins_collected': 'Monete raccolte',
                'final_mode': 'Modalità finale',
                'level_completed': 'LIVELLO COMPLETATO!',
                'congratulations': 'CONGRATULAZIONI!',
                
                # EN: Player mode
                # IT: Modalità del giocatore
                'small_dante': 'Piccolo Dante',
                'large_dante': 'Grande Dante',
                'fire_dante': 'Dante Fuoco',
                'unknown_mode': 'Sconosciuto',
                'use_arrows_navigate': 'Usa le frecce ↑↓ per navigare, Invio per selezionare',
                
                # EN: Graphics options menu
                # IT: Menu opzioni grafiche
                'select_graphics_quality': 'Seleziona la qualità grafica',
                'vector_simple': 'Grafica vettoriale semplice (prestazioni migliori)',
                'vector_enhanced': 'Grafica vettoriale migliorata (bilanciata)',
                'png_quality': 'Immagini PNG (alta qualità)',
                'aaa_quality': 'Grafica AAA (qualità migliore)',
                'changes_next_start': 'Nota: Le modifiche avranno effetto al prossimo avvio',
                
                # EN: Main menu strings
                # IT: Stringhe menu principale
                'divine_comedy_subtitle': 'La Divina Commedia - Videogioco',
                'back_to_menu': 'Torna al Menu'
            },
            'en': {
                # EN: Main menu
                # IT: Menu principale
                'game_title': '★ DANTE & VIRGILIO ★',
                'start_game': 'Start Game',
                'instructions': 'Instructions',
                'commands': 'Commands',
                'graphics_options': 'Graphics Options',
                'language': 'Language',
                'exit': 'Exit',
                
                # EN: Instructions menu
                # IT: Menu istruzioni
                'instructions_title': 'Welcome to Dante & Virgilio!',
                'game_objective': 'Game Objective:',
                'game_objective_text': 'Guide Dante through the levels of the Divine Comedy.',
                'controls': 'Controls:',
                'control_left': ' - Left Arrow: Move Dante left',
                'control_right': ' - Right Arrow: Move Dante right',
                'control_up': ' - Up Arrow: Jump',
                'control_run': ' - Ctrl + Arrows: Run',
                'control_fire': ' - Space: Shoot fireballs (if available)',
                'control_r': ' - R: Show/Hide info panel',
                'powerups': 'Power-ups:',
                'powerups_text': 'Collect coins and power-ups to improve your abilities.',
                'good_luck': 'Good luck on your journey!',
                'back_to_menu': 'Press Esc to return to Menu',
                
                # EN: Commands menu
                # IT: Menu comandi
                'commands_settings': 'Command Settings',
                
                # EN: Graphics options menu
                # IT: Menu opzioni grafiche
                'graphics_options_title': 'Graphics Options',
                'very_low': 'Very Low',
                'low': 'Low',
                'high': 'High',
                'very_high': 'Very High',
                'graphics_desc': 'Very Low: Simple vector graphics (best performance)\nLow: Enhanced vector graphics (balanced)\nHigh: PNG images (high quality)\nVery High: AAA Graphics and PNG images (best quality)',
                
                # EN: Language menu
                # IT: Menu lingua
                'language_selection': 'Language Selection',
                'english': 'English',
                'italian': 'Italiano',
                
                # EN: Game
                # IT: Gioco
                'score': 'Score',
                'lives': 'Lives',
                'time': 'Time',
                'coins': 'Coins',
                'final_score': 'Final Score',
                'game_over': 'GAME OVER',
                'you_win': 'YOU WIN!',
                'paused': 'PAUSED',
                'pause_instruction': 'Press P to resume',
                'level_complete': 'Level Complete!',
                
                # EN: Power-ups
                # IT: Potenziamenti, power-up
                'fire_mode': 'Fire Mode!',
                'speed_boost': 'Speed Boost!',
                'extra_life': 'Extra Life!',
                'power_up': 'Power-up!',
                
                # EN: Support
                # IT: Supporto
                'support_text': 'Buy me a coffee to support my work: https://buymeacoffee.com/daniele.campione',
                
                # EN: Game over and victory messages
                # IT: Messaggi di game over e vittoria
                'dante_fallen': 'DANTE HAS FALLEN!',
                'press_esc_menu': 'Press ESC to return to main menu',
                'final_score_text': 'Final score',
                'coins_collected': 'Coins collected',
                'final_mode': 'Final mode',
                'level_completed': 'LEVEL COMPLETED!',
                'congratulations': 'CONGRATULATIONS!',
                
                # EN: Player mode
                # IT: Modalità del giocatore
                'small_dante': 'Small Dante',
                'large_dante': 'Large Dante',
                'fire_dante': 'Fire Dante',
                'unknown_mode': 'Unknown',
                
                'final_mode': 'Final mode',
                
                # EN: Graphics options menu
                # IT: Menu opzioni grafiche
                'select_graphics_quality': 'Select game graphics quality',
                'vector_simple': 'Simple vector graphics (best performance)',
                'vector_enhanced': 'Enhanced vector graphics (balanced)',
                'png_quality': 'High quality PNG images (high quality)',
                'aaa_quality': 'High quality PNG images (best quality)',
                'changes_next_start': 'Note: Changes will take effect on next game start',
                
                # EN: Main menu strings
                # IT: Stringhe menu principale
                'divine_comedy_subtitle': 'The Divine Comedy - Video Game',
                'use_arrows_navigate': 'Use ↑↓ arrows to navigate, Enter to select',
                'final_mode': 'Final mode'
            }
        }
        
        # EN: Load saved language if it exists
        # IT: Carica la lingua salvata se esiste
        self.load_language_preference()
    
    def get_text(self, key):
        """
        EN: Gets the translated text for the specified key  
        IT: Ottiene il testo tradotto per la chiave specificata
        """
        return self.translations.get(self.current_language, {}).get(key, key)
    
    def set_language(self, language_code):
        """
        EN: Set the current language
        IT: Imposta la lingua corrente
        """
        if language_code in self.translations:
            self.current_language = language_code
            self.save_language_preference()
            return True
        return False
    
    def get_current_language(self):
        """
        EN: Returns the current language code
        IT: Restituisce il codice della lingua corrente
        """
        return self.current_language
    
    def get_available_languages(self):
        """
        EN: Returns the list of available languages
        IT: Restituisce la lista delle lingue disponibili
        """
        return list(self.translations.keys())
    
    def save_language_preference(self):
        """
        EN: Save the language preference to a JSON file
        IT: Salva la preferenza della lingua in un file JSON
        """
        try:
            preference = {'language': self.current_language}
            with open('language_preference.json', 'w', encoding='utf-8') as f:
                json.dump(preference, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Errore nel salvare la preferenza della lingua: {e}")
    
    def load_language_preference(self):
        """
        EN: Load the language preference from the JSON file
        IT: Carica la preferenza della lingua dal file JSON
        """
        try:
            if os.path.exists('language_preference.json'):
                with open('language_preference.json', 'r', encoding='utf-8') as f:
                    preference = json.load(f)
                    language = preference.get('language', 'it')
                    if language in self.translations:
                        self.current_language = language
        except Exception as e:
            print(f"Errore nel caricare la preferenza della lingua: {e}")
            self.current_language = 'it'  # EN: Fallback to the default language
                                          # IT: Fallback alla lingua predefinita

# EN: Global instance of the internationalization system
# IT: Istanza globale del sistema di internazionalizzazione
i18n = I18n()

# EN: Convenience function to get translations
# IT: Funzione di convenienza per ottenere le traduzioni
def _(key):
    """
    EN: Convenience function to get the translated text
    IT: Funzione di convenienza per ottenere il testo tradotto
    """
    return i18n.get_text(key)