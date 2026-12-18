# teste_grade_sudoku.py
from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager
from kivy.core.window import Window

Window.size = (450, 700)  # Um pouco maior para a grade

from ui.game_screen_original import GameScreen

class TestApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Light"
        
        sm = ScreenManager()
        sm.add_widget(GameScreen(name='game'))
        return sm

if __name__ == '__main__':
    TestApp().run()