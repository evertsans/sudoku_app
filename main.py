# main.py - VERSÃO FINAL
from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager, SlideTransition
from kivy.core.window import Window
from config import Config

# Tamanho da janela (para desenvolvimento)
Window.size = (400, 700)
Window.clearcolor = (1, 1, 1, 1)

from ui.menu_screen import MenuScreen
from ui.game_screen import GameScreen
from ui.history_screen import HistoryScreen

class SudokuApp(MDApp):
    def build(self):
        # Configurações do tema
        self.theme_cls.theme_style = "Light"
        self.theme_cls.primary_palette = "Blue"
        self.theme_cls.accent_palette = "Purple"
        
        # Informações do app
        self.title = Config.APP_NAME
        self.icon = 'data/icon.png'
        
        # Gerenciador de telas com transição
        self.sm = ScreenManager()
        self.sm.transition = SlideTransition(duration=0.3, direction='left')
        
        # Adiciona telas
        self.sm.add_widget(MenuScreen(name='menu'))
        self.sm.add_widget(GameScreen(name='game'))
        self.sm.add_widget(HistoryScreen(name='history'))
        
        return self.sm
    
    def on_start(self):
        print("=" * 50)
        print(f"{Config.APP_NAME} v{Config.APP_VERSION}")
        print(f"Desenvolvido por {Config.APP_AUTHOR}")
        print("=" * 50)
    
    def on_pause(self):
        # Quando o app for minimizado
        return True
    
    def on_resume(self):
        # Quando o app voltar
        pass

if __name__ == '__main__':
    SudokuApp().run()