
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager
from ui.menu_screen import MenuScreen
from ui.game_screen_00 import GameScreen
from sudoku.game import SudokuGame

class SudokuApp(App):
    def build(self):
        self.sm = ScreenManager()
        self.sm.add_widget(MenuScreen(name='menu'))
        self.sm.add_widget(GameScreen(name='game'))
        return self.sm
    
    def start_game(self, difficulty):
        # Cria novo jogo
        self.game = SudokuGame(difficulty)
        puzzle = self.game.new_game()
        
        # Passa para a tela de jogo
        game_screen = self.sm.get_screen('game')
        game_screen.start_game(puzzle, self.game)
        
        self.sm.current = 'game'

if __name__ == '__main__':
    SudokuApp().run()