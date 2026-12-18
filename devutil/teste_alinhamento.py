# teste_alinhamento.py
from kivymd.app import MDApp
from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window

Window.size = (400, 500)

# Usa o SudokuGrid corrigido
from ui.components.sudoku_grid import SudokuGrid

class TestApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Light"
        
        layout = BoxLayout(orientation='vertical', padding=20)
        
        # Cria grade
        grid = SudokuGrid()
        
        # Carrega puzzle de teste
        test_puzzle = [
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
        grid.load_puzzle(test_puzzle)
        
        layout.add_widget(grid)
        return layout

if __name__ == '__main__':
    TestApp().run()