# sudoku/generator.py - VERSÃO SIMPLIFICADA E FUNCIONAL
import random

class SudokuGenerator:
    def __init__(self):
        self.board = [[0 for _ in range(9)] for _ in range(9)]
    
    def generate(self, difficulty='medium'):
        """Gera um tabuleiro de Sudoku completo e depois remove números"""
        # 1. Gera tabuleiro completo
        self._generate_full_board()
        solution = [num for row in self.board for num in row]
        
        # 2. Cria cópia para o puzzle
        puzzle = solution[:]
        
        # 3. Remove números baseado na dificuldade
        removal_map = {
            'easy': 35,
            'medium': 45, 
            'hard': 55,
            'expert': 60
        }
        
        cells_to_remove = removal_map.get(difficulty, 45)
        positions = list(range(81))
        random.shuffle(positions)
        
        for i in range(min(cells_to_remove, len(positions))):
            puzzle[positions[i]] = 0
        
        return puzzle, solution
    
    def _generate_full_board(self):
        """Gera um tabuleiro completo usando backtracking"""
        # Limpa tabuleiro
        self.board = [[0 for _ in range(9)] for _ in range(9)]
        
        # Preenche diagonal 3x3 (cada caixa independente)
        for i in range(0, 9, 3):
            self._fill_box(i, i)
        
        # Resolve o resto
        self._solve_sudoku()
    
    def _fill_box(self, row, col):
        """Preenche uma caixa 3x3 com números aleatórios"""
        nums = list(range(1, 10))
        random.shuffle(nums)
        
        for i in range(3):
            for j in range(3):
                self.board[row + i][col + j] = nums.pop()
    
    def _solve_sudoku(self):
        """Resolve Sudoku usando backtracking"""
        empty = self._find_empty()
        if not empty:
            return True
        
        row, col = empty
        nums = list(range(1, 10))
        random.shuffle(nums)
        
        for num in nums:
            if self._is_valid(row, col, num):
                self.board[row][col] = num
                
                if self._solve_sudoku():
                    return True
                
                self.board[row][col] = 0
        
        return False
    
    def _find_empty(self):
        """Encontra célula vazia"""
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    return (i, j)
        return None
    
    def _is_valid(self, row, col, num):
        """Verifica se número é válido na posição"""
        # Linha
        for j in range(9):
            if self.board[row][j] == num:
                return False
        
        # Coluna
        for i in range(9):
            if self.board[i][col] == num:
                return False
        
        # Caixa 3x3
        box_row = (row // 3) * 3
        box_col = (col // 3) * 3
        
        for i in range(3):
            for j in range(3):
                if self.board[box_row + i][box_col + j] == num:
                    return False
        
        return True