# teste_final.py
from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager
import traceback

print("=" * 60)
print("TESTE FINAL - GameScreen com on_pre_enter")
print("=" * 60)

# Importa SEU GameScreen corrigido
from ui.game_screen_original import GameScreen

class TestApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Light"
        
        sm = ScreenManager()
        sm.add_widget(GameScreen(name='game'))
        
        print("✅ App construído")
        return sm

if __name__ == '__main__':
    try:
        TestApp().run()
    except Exception as e:
        print("\n❌ ERRO:")
        traceback.print_exc()