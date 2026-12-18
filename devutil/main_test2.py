# main_test2.py
from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager
import traceback

class SudokuApp(MDApp):
    def build(self):
        try:
            self.theme_cls.theme_style = "Light"
            self.theme_cls.primary_palette = "Blue"
            
            sm = ScreenManager()
            
            print("1. Tentando importar menu_screen...")
            from ui.menu_screen import MenuScreen
            print("   ✅ MenuScreen importado")
            
            print("2. Tentando importar game_screen...")
            from ui.game_screen_00 import GameScreen
            print("   ✅ GameScreen importado")
            
            print("3. Adicionando telas ao ScreenManager...")
            sm.add_widget(MenuScreen(name='menu'))
            print("   ✅ MenuScreen adicionado")
            
            sm.add_widget(GameScreen(name='game'))
            print("   ✅ GameScreen adicionado")
            
            print("✅ Todos os imports funcionaram!")
            return sm
            
        except Exception as e:
            print("❌ ERRO DETECTADO:")
            print("=" * 50)
            traceback.print_exc()
            print("=" * 50)
            
            # Fallback simples
            from kivy.uix.label import Label
            return Label(text=f"Erro: {str(e)[:50]}...")

if __name__ == '__main__':
    SudokuApp().run()