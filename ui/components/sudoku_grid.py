# ui/components/sudoku_grid.py - CORREÇÃO
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from kivy.graphics import Color, Line, Rectangle
from kivy.metrics import dp

class SudokuCell(TextInput):
    def __init__(self, row, col, **kwargs):
        super().__init__(**kwargs)
        self.row = row
        self.col = col
        
        # Configurações de texto
        self.multiline = False
        self.halign = 'center'
        self.valign = 'middle'
        self.font_size = dp(28)
        self.font_name = 'Roboto'
        
        # Aceita apenas números
        self.input_filter = 'int'
        self.input_type = 'number'
        
        # Remove bordas padrão
        self.background_normal = ''
        self.background_active = ''
        self.background_color = (1, 1, 1, 0)
        
        self.foreground_color = (0, 0, 0, 1)
        
        # IMPORTANTE: Dois tipos de bloqueio
        self.is_fixed = False      # Célula FIXA do puzzle (nunca pode ser editada)
        self.is_locked = False      # Célula TEMPORARIAMENTE bloqueada? (não usaremos)
        
        self.original_value = None
        
        self.size_hint = (1, 1)
        self.size = (0, 0)
    
    def on_touch_down(self, touch):
        """Só permite clicar se não for célula FIXA"""
        if self.collide_point(*touch.pos):
            if self.is_fixed:
                # Feedback visual
                self.background_color = (1, 0.8, 0.8, 0.5)
                from kivy.clock import Clock
                Clock.schedule_once(lambda dt: self._reset_background(), 0.2)
                return False
        return super().on_touch_down(touch)
    
    def _reset_background(self):
        """Restaura cor de fundo original"""
        if self.is_fixed:
            self.background_color = (0.95, 0.95, 1, 0.3)
        else:
            self.background_color = (1, 1, 1, 0)
    
    def insert_text(self, substring, from_undo=False):
        """Permite edição apenas se NÃO for célula FIXA"""
        if self.is_fixed:
            return ''
        
        if len(self.text) > 0:
            self.text = ''
        
        if substring.isdigit() and '1' <= substring <= '9':
            return super().insert_text(substring, from_undo)
        return ''
    
    def keyboard_on_key_down(self, window, keycode, text, modifiers):
        """Processa teclas especiais como TAB"""
        if keycode[1] == 'tab':
            grid = self.parent
            if hasattr(grid, 'focus_next_cell'):
                grid.focus_next_cell(self)
            return True
        return super().keyboard_on_key_down(window, keycode, text, modifiers)

class SudokuGrid(GridLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        self.cols = 9
        self.spacing = [0, 0]
        self.padding = [0, 0]
        self.size_hint = (1, 1)
        
        # Cria células
        self.cells = []
        self.cell_matrix = [[None for _ in range(9)] for _ in range(9)]
        
        for row in range(9):
            for col in range(9):
                cell = SudokuCell(row, col)
                self.cells.append(cell)
                self.cell_matrix[row][col] = cell
                self.add_widget(cell)
        
        self.solution = []
        self.bind(pos=self._draw_all_borders, size=self._draw_all_borders)
    
    def _draw_all_borders(self, *args):
        """Desenha todas as bordas da grade"""
        if self.width == 0 or self.height == 0:
            return
            
        self.canvas.before.clear()
        self.canvas.after.clear()
        
        with self.canvas.before:
            Color(1, 1, 1, 1)
            Rectangle(pos=self.pos, size=self.size)
            
            box_w = self.width / 3
            box_h = self.height / 3
            
            for box_row in range(3):
                for box_col in range(3):
                    x = self.x + box_col * box_w
                    y = self.y + box_row * box_h
                    
                    if (box_row + box_col) % 2 == 0:
                        Color(0.95, 0.97, 0.98, 1)
                    else:
                        Color(0.98, 0.97, 0.95, 1)
                    
                    Rectangle(pos=(x, y), size=(box_w, box_h))
        
        with self.canvas.after:
            Color(0, 0, 0, 1)
            Line(rectangle=[self.x, self.y, self.width, self.height], width=2)
            
            for i in range(1, 3):
                y = self.y + i * (self.height / 3)
                Line(points=[self.x, y, self.x + self.width, y], width=2)
                
                x = self.x + i * (self.width / 3)
                Line(points=[x, self.y, x, self.y + self.height], width=2)
    
    def load_puzzle(self, puzzle):
        """
        Carrega um puzzle no tabuleiro
        puzzle: lista de 81 inteiros (0 para vazio)
        """
        if len(puzzle) != 81:
            return
        
        for i, cell in enumerate(self.cells):
            value = puzzle[i]
            if value != 0:
                cell.text = str(value)
                cell.foreground_color = (0.2, 0.3, 0.6, 1)  # Azul escuro
                cell.is_fixed = True
                cell.readonly = True
                cell.background_color = (0.95, 0.95, 1, 0.3)  # Fundo azulado claro
            else:
                cell.text = ''
                cell.is_fixed = False
                cell.readonly = False
                cell.foreground_color = (0, 0, 0, 1)
                cell.background_color = (1, 1, 1, 0)
        
        self._focus_first_empty()
    
    def load_user_state(self, user_state):
        """
        Carrega o estado do usuário (valores preenchidos por ele)
        Respeita as células fixas do puzzle
        """
        if len(user_state) != 81:
            return
        
        for i, cell in enumerate(self.cells):
            if not cell.is_fixed:  # Só altera células NÃO fixas
                value = user_state[i]
                if value != 0:
                    cell.text = str(value)
                    cell.foreground_color = (0, 0, 0, 1)  # Preto para entradas do usuário
                else:
                    cell.text = ''
    
    def get_current_state(self):
        """Retorna o estado atual do tabuleiro (incluindo valores do usuário)"""
        state = []
        for cell in self.cells:
            if cell.text and cell.text.isdigit():
                state.append(int(cell.text))
            else:
                state.append(0)
        return state
    
    def get_fixed_mask(self):
        """Retorna máscara das células fixas (1 = fixa, 0 = editável)"""
        mask = []
        for cell in self.cells:
            mask.append(1 if cell.is_fixed else 0)
        return mask
    
    def _focus_first_empty(self):
        """Coloca foco na primeira célula vazia NÃO fixa"""
        for cell in self.cells:
            if not cell.is_fixed and not cell.text:
                cell.focus = True
                break
    
    def focus_next_cell(self, current_cell):
        """Move foco para a próxima célula editável"""
        current_row = current_cell.row
        current_col = current_cell.col
        start_idx = current_row * 9 + current_col + 1
        
        for i in range(start_idx, 81):
            cell = self.cells[i]
            if not cell.is_fixed:
                cell.focus = True
                return
        
        for i in range(0, start_idx):
            cell = self.cells[i]
            if not cell.is_fixed:
                cell.focus = True
                return
    
    def set_solution(self, solution):
        if len(solution) == 81:
            self.solution = solution
    
    def clear_user_input(self):
        """Limpa apenas as células editáveis"""
        for cell in self.cells:
            if not cell.is_fixed:
                cell.text = ''
                cell.background_color = (1, 1, 1, 0)