# sudoku/game.py
import copy
import time
from typing import Optional, Tuple
from sudoku.generator import SudokuGenerator


class SudokuGame:
    def __init__(self, difficulty='medium'):
        self.difficulty = difficulty
        self.generator = SudokuGenerator()
        self.puzzle = None
        self.solution = None
        self.user_board = None
        self.start_time = None
        self.errors = 0
        
    def new_game(self):
        """Inicia um novo jogo"""
        self.puzzle, self.solution = self.generator.generate(self.difficulty)
        self.user_board = copy.deepcopy(self.puzzle)
        self.start_time = time.time()
        self.errors = 0
        return self.puzzle
    
    def set_cell(self, row: int, col: int, value: int) -> bool:
        """Define um valor no tabuleiro do usuário"""
        # Verifica se é uma célula editável (não era dica)
        if self.puzzle[row][col] != 0:
            return False  # Célula fixa
        
        old_value = self.user_board[row][col]
        self.user_board[row][col] = value
        
        # Verifica se é válido
        if value != 0 and not self._is_move_valid(row, col, value):
            self.errors += 1
            return False
        
        return True
    
    def _is_move_valid(self, row: int, col: int, value: int) -> bool:
        """Verifica se um movimento é válido"""
        # Temporariamente remove o valor para verificação
        temp = self.user_board[row][col]
        self.user_board[row][col] = 0
        
        # Verifica linha
        for j in range(9):
            if self.user_board[row][j] == value:
                self.user_board[row][col] = temp
                return False
        
        # Verifica coluna
        for i in range(9):
            if self.user_board[i][col] == value:
                self.user_board[row][col] = temp
                return False
        
        # Verifica caixa 3x3
        box_row = (row // 3) * 3
        box_col = (col // 3) * 3
        
        for i in range(3):
            for j in range(3):
                if self.user_board[box_row + i][box_col + j] == value:
                    self.user_board[row][col] = temp
                    return False
        
        self.user_board[row][col] = temp
        return True
    
    def get_hint(self) -> Optional[Tuple[int, int, int]]:
        """Fornece uma dica: (row, col, value)"""
        # Encontra uma célula vazia
        for i in range(9):
            for j in range(9):
                if self.user_board[i][j] == 0 and self.puzzle[i][j] == 0:
                    return (i, j, self.solution[i][j])
        return None
    
    def check_solution(self) -> bool:
        """Verifica se o usuário completou corretamente"""
        return self.user_board == self.solution
    
    def is_complete(self) -> bool:
        """Verifica se todas as células estão preenchidas"""
        for row in self.user_board:
            if 0 in row:
                return False
        return True
    
    def get_elapsed_time(self) -> int:
        """Retorna tempo decorrido em segundos"""
        if self.start_time:
            return int(time.time() - self.start_time)
        return 0