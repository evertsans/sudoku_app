# teste_final_completo.py
from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager
from kivy.core.window import Window

Window.size = (450, 700)

print("=" * 60)
print("TESTE FINAL - App Completo com Navegação")
print("=" * 60)

class SudokuApp(MDApp):
    def build(self):
        print("1. Configurando tema...")
        self.theme_cls.theme_style = "Light"
        self.theme_cls.primary_palette = "Blue"
        
        print("2. Criando ScreenManager...")
        self.sm = ScreenManager()
        
        print("3. Importando telas...")
        from ui.menu_screen import MenuScreen
        from ui.game_screen_original import GameScreen
        
        print("4. Adicionando telas ao manager...")
        self.sm.add_widget(MenuScreen(name='menu'))
        self.sm.add_widget(GameScreen(name='game'))
        
        print("5. Definindo tela inicial...")
        self.sm.current = 'menu'
        
        print("✅ App construído com sucesso!")
        return self.sm
    
    def on_start(self):
        print("\n" + "=" * 60)
        print("APP INICIADO - Use os botões para navegar!")
        print("=" * 60)

if __name__ == '__main__':
    try:
        SudokuApp().run()
    except Exception as e:
        print(f"\n❌ ERRO: {e}")
        import traceback
        traceback.print_exc()