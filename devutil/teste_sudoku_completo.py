# teste_sudoku_completo.py
from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager
from kivy.core.window import Window

Window.size = (450, 700)

print("=" * 60)
print("SUDOKU APP - VERSÃO COMPLETA")
print("=" * 60)

class SudokuApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Light"
        self.theme_cls.primary_palette = "Blue"
        
        self.sm = ScreenManager()
        
        # Importa telas
        from ui.menu_screen import MenuScreen
        from ui.game_screen_original import GameScreen
        
        # Cria e adiciona telas
        menu = MenuScreen(name='menu')
        game = GameScreen(name='game')
        
        self.sm.add_widget(menu)
        self.sm.add_widget(game)
        
        # Inicia no menu
        self.sm.current = 'menu'
        
        print("✅ App construído!")
        print(f"Telas: {self.sm.screen_names}")
        
        return self.sm
    
    def on_start(self):
        print("\n" + "=" * 60)
        print("INSTRUÇÕES:")
        print("1. No menu, escolha uma dificuldade")
        print("2. No jogo, clique nas células para digitar números (1-9)")
        print("3. Use os botões: Verificar, Dica, Novo, Menu")
        print("=" * 60)

if __name__ == '__main__':
    SudokuApp().run()