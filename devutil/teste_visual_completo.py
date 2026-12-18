# teste_visual_completo.py
from kivymd.app import MDApp
from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window

Window.size = (450, 550)

# Importa a grade corrigida
from ui.components.sudoku_grid import SudokuGrid

class TestApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Light"
        
        layout = BoxLayout(orientation='vertical', padding=30)
        
        # Cria grade
        grid = SudokuGrid()
        
        # Puzzle de exemplo (famoso)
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
        
        grid.load_puzzle(puzzle)
        layout.add_widget(grid)
        
        return layout

if __name__ == '__main__':
    TestApp().run()