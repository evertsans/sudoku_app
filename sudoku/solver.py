import random
import copy

class SudokuSolver:
    def _init_(self, board):
        self.board = copy.deepcopy(board)
        self.solutions = []
    
    def solve(self, find_all=False, max_solutions=2):
        """Resolve o Sudoku, opcionalmente encontra múltiplas soluções"""
        self._solve_recursive(find_all, max_solutions)
        return len(self.solutions) > 0
    
    def _solve_recursive(self, find_all, max_solutions):
        """Função recursiva de backtracking"""
        if len(self.solutions) >= max_solutions and not find_all:
            return
        
        empty = self._find_empty()
        if not empty:
            self.solutions.append(copy.deepcopy(self.board))
            return
        
        row, col = empty
        
        # Ordem aleatória para encontrar soluções diferentes
        numbers = list(range(1, 10))
        random.shuffle(numbers)
        
        for num in numbers:
            if self._is_valid(row, col, num):
                self.board[row][col] = num
                self._solve_recursive(find_all, max_solutions)
                self.board[row][col] = 0
                
                if len(self.solutions) >= max_solutions and not find_all:
                    return
    
    def _find_empty(self):
        """Encontra célula vazia"""
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    return (i, j)
        return None
    
    def _is_valid(self, row, col, num):
        """Verifica validade (mesma lógica do gerador)"""
        # ... implementação similar ao gerador
        pass