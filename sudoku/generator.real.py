import random
import copy
from typing import List, Tuple, Optional

class SudokuGenerator:
    def _init_(self):
        self.board = [[0 for _ in range(9)] for _ in range(9)]
        self.solution = None
    
    def generate(self, difficulty='medium') -> Tuple[List[List[int]], List[List[int]]]:
        """
        Gera um tabuleiro de Sudoku com solução
        Retorna: (puzzle, solution)
        """
        # Cria um tabuleiro completo
        self._generate_full_board()
        self.solution = copy.deepcopy(self.board)
        
        # Cria o puzzle removendo números
        puzzle = self._create_puzzle(difficulty)
        
        return puzzle, self.solution
    
    def _generate_full_board(self):
        """Gera um tabuleiro completo e válido"""
        # Começa com tabuleiro vazio
        self.board = [[0 for _ in range(9)] for _ in range(9)]
        
        # Preenche a diagonal 3x3 (cada caixa é independente)
        for i in range(0, 9, 3):
            self._fill_box(i, i)
        
        # Resolve o resto do tabuleiro
        self._solve_board()
    
    def _fill_box(self, row: int, col: int):
        """Preenche uma caixa 3x3 com números aleatórios"""
        numbers = list(range(1, 10))
        random.shuffle(numbers)
        
        for i in range(3):
            for j in range(3):
                self.board[row + i][col + j] = numbers.pop()
    
    def _solve_board(self) -> bool:
        """Resolve o tabuleiro usando backtracking com MRV"""
        empty = self._find_empty_cell()
        if not empty:
            return True
        
        row, col = empty
        
        # Tenta números em ordem aleatória para variedade
        numbers = list(range(1, 10))
        random.shuffle(numbers)
        
        for num in numbers:
            if self._is_valid(row, col, num):
                self.board[row][col] = num
                
                if self._solve_board():
                    return True
                
                self.board[row][col] = 0
        
        return False
    
    def _find_empty_cell(self) -> Optional[Tuple[int, int]]:
        """Encontra célula vazia usando Minimum Remaining Values (MRV)"""
        empty_cells = []
        
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    # Conta possibilidades válidas
                    count = 0
                    for num in range(1, 10):
                        if self._is_valid(i, j, num):
                            count += 1
                    empty_cells.append((i, j, count))
        
        if not empty_cells:
            return None
        
        # Ordena por menor número de possibilidades (MRV)
        empty_cells.sort(key=lambda x: x[2])
        return empty_cells[0][0], empty_cells[0][1]
    
    def _is_valid(self, row: int, col: int, num: int) -> bool:
        """Verifica se um número é válido na posição"""
        # Verifica linha
        for j in range(9):
            if self.board[row][j] == num:
                return False
        
        # Verifica coluna
        for i in range(9):
            if self.board[i][col] == num:
                return False
        
        # Verifica caixa 3x3
        box_row = (row // 3) * 3
        box_col = (col // 3) * 3
        
        for i in range(3):
            for j in range(3):
                if self.board[box_row + i][box_col + j] == num:
                    return False
        
        return True
    
    def _create_puzzle(self, difficulty: str):
        """Cria o puzzle removendo números baseado na dificuldade"""
        # Remove números do tabuleiro completo para criar o puzzle
        puzzle = [row[:] for row in self.board]  # Cria cópia
        
        # Define quantos números remover por dificuldade
        removal_count = {
            'easy': 35,
            'medium': 45,
            'hard': 55,
            'expert': 60
        }.get(difficulty, 45)
        
        # Lista de todas as posições
        positions = [(i, j) for i in range(9) for j in range(9)]
        import random
        random.shuffle(positions)
        
        removed = 0
        for row, col in positions:
            if removed >= removal_count:
                break
            
            # Salva o valor original
            original = puzzle[row][col]
            puzzle[row][col] = 0
            
            # Verifica se ainda tem solução única (simplificado)
            if self._has_unique_solution_simple(puzzle):
                removed += 1
            else:
                puzzle[row][col] = original  # Restaura
        
        # Converte para lista 1D
        return [num for row in puzzle for num in row]
    
    def _has_unique_solution_simple(self, board):
        """Verificação simplificada de solução única"""
        # Para desenvolvimento, assume que tem solução única
        # Em uma versão real, implementaria verificação completa
        return True