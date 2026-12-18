# teste_game_isolado.py
from kivymd.app import MDApp
from kivy.core.window import Window
import sys
import os

# Adiciona o caminho
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

Window.size = (450, 650)

print("=" * 60)
print("TESTE ISOLADO DO GameScreen")
print("=" * 60)

# Importa APÓS configurar o path
from ui.game_screen_original import GameScreen

class TestApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Light"
        
        # Cria GameScreen DIRETAMENTE
        screen = GameScreen()
        screen.difficulty = 'easy'  # Define dificuldade
        
        print(f"GameScreen criado: {screen}")
        print(f"screen.layout = {screen.layout}")
        
        return screen

if __name__ == '__main__':
    try:
        TestApp().run()
    except Exception as e:
        print(f"\n❌ ERRO: {e}")
        import traceback
        traceback.print_exc()