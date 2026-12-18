# main.py CORRIGIDO
from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.lang import Builder
import os

# Carrega arquivos KV se tiver
# Builder.load_file('ui/kv/menu.kv')

class MenuScreen(Screen):
    pass

class GameScreen(Screen):
    pass

class SudokuApp(MDApp):
    def build(self):
        # Configura tema
        self.theme_cls.theme_style = "Light"
        self.theme_cls.primary_palette = "Blue"
        
        # Cria gerenciador de telas
        sm = ScreenManager()
        
        # Adiciona telas
        sm.add_widget(MenuScreen(name='menu'))
        sm.add_widget(GameScreen(name='game'))
        
        return sm

if __name__ == '__main__':
    SudokuApp().run()