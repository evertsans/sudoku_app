# teste_numeros_visiveis.py
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window

Window.size = (400, 450)

# Cria uma versão MÍNIMA para teste
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput

class SimpleSudokuCell(TextInput):
    def __init__(self, value, **kwargs):
        super().__init__(**kwargs)
        self.multiline = False
        self.halign = 'center'
        self.font_size = '24sp'
        self.size_hint = (None, None)
        self.size = (40, 40)
        
        if value != 0:
            self.text = str(value)
            self.foreground_color = (0, 0, 0.5, 1)  # Azul
            self.background_color = (0.95, 0.95, 0.95, 1)
        else:
            self.text = ''
            self.background_color = (1, 1, 1, 1)

class SimpleSudokuGrid(GridLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cols = 9
        self.spacing = [1, 1]
        self.size_hint = (None, None)
        self.size = (370, 370)
        
        # Puzzle de teste VISÍVEL
        puzzle = [
            5, 3, 0, 0, 7, 0, 0, 0, 0,
            6, 0, 0, 1, 9, 5, 0, 0, 0,
            0, 9, 8, 0, 0, 0, 0, 6, 0,
            8, 0, 0, 0, 6, 0, 0, 0, 3,
            4, 0, 0, 8, 0, 3, 0, 0, 1,
            7, 0, 0, 0, 2, 0, 0, 0, 6,
            0, 6, 0, 0, 0, 0, 2, 8, 0,
            0, 0, 0, 4, 1, 9, 0, 0, 5,
            0, 0, 0, 0, 8, 0, 0, 7, 9
        ]
        
        for value in puzzle:
            self.add_widget(SimpleSudokuCell(value))

class TestApp(App):
    def build(self):
        layout = BoxLayout(padding=20)
        layout.add_widget(SimpleSudokuGrid())
        return layout

if __name__ == '__main__':
    TestApp().run()