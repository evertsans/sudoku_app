# teste_garantido.py
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window
import sys
import os

# Adiciona o caminho atual
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

Window.size = (450, 550)
Window.clearcolor = (0.9, 0.9, 0.9, 1)  # Fundo cinza claro

print("=" * 60)
print("TESTE GARANTIDO - Números DEVEM aparecer")
print("=" * 60)

# Cria a grade INLINE para garantir
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from kivy.graphics import Color, Line, Rectangle

class SimpleCell(TextInput):
    def __init__(self, value, **kwargs):
        super().__init__(**kwargs)
        self.multiline = False
        self.halign = 'center'
        self.font_size = '24sp'
        self.size_hint = (None, None)
        self.size = (44, 44)
        self.background_normal = ''
        self.background_active = ''
        
        if value != 0:
            self.text = str(value)
            self.foreground_color = (0.2, 0.3, 0.6, 1)
            self.background_color = (0.95, 0.96, 0.98, 0.3)
        else:
            self.text = ''
            self.foreground_color = (0, 0, 0, 1)
            self.background_color = (1, 1, 1, 0)

class SimpleGrid(GridLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cols = 9
        self.spacing = [0, 0]
        self.padding = [2, 2]
        self.size_hint = (None, None)
        self.size = (400, 400)
        
        # Puzzle VISÍVEL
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
        
        # Desenha fundo e bordas PRIMEIRO
        self._draw_background()
        
        # Depois adiciona células com números
        for value in puzzle:
            self.add_widget(SimpleCell(value))
    
    def _draw_background(self):
        """Desenha TUDO no fundo"""
        with self.canvas.before:
            # Fundo branco
            Color(1, 1, 1, 1)
            Rectangle(pos=self.pos, size=self.size)
            
            # Caixas 3x3 coloridas
            box_w = self.width / 3
            box_h = self.height / 3
            
            for r in range(3):
                for c in range(3):
                    x = self.x + c * box_w
                    y = self.y + r * box_h
                    
                    if (r + c) % 2 == 0:
                        Color(0.95, 0.97, 0.98, 1)
                    else:
                        Color(0.98, 0.97, 0.95, 1)
                    
                    Rectangle(pos=(x, y), size=(box_w, box_h))
            
            # Bordas
            Color(0, 0, 0, 1)
            
            # Externa
            Line(rectangle=[self.x, self.y, self.width, self.height], width=3)
            
            # Entre caixas
            for i in range(1, 3):
                y = self.y + i * box_h
                Line(points=[self.x, y, self.x + self.width, y], width=2)
                
                x = self.x + i * box_w
                Line(points=[x, self.y, x, self.y + self.height], width=2)

class TestApp(App):
    def build(self):
        layout = BoxLayout(padding=30)
        layout.add_widget(SimpleGrid())
        return layout

if __name__ == '__main__':
    print("Iniciando teste...")
    print("Os números DEVEM estar visíveis!")
    TestApp().run()