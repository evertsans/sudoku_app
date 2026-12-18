# teste_bordas.py
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.graphics import Color, Line, Rectangle
from kivy.core.window import Window

Window.size = (400, 400)

class TestGrid(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size = (300, 300)
        self.pos = (50, 50)
        self._draw_grid()
    
    def _draw_grid(self):
        with self.canvas:
            # Fundo branco
            Color(1, 1, 1, 1)
            Rectangle(pos=self.pos, size=self.size)
            
            # Bordas externas
            Color(0, 0, 0, 1)
            Line(rectangle=[self.x, self.y, self.width, self.height], width=3)
            
            # Linhas grossas internas (caixas 3x3)
            for i in range(1, 3):
                # Horizontal
                y = self.y + i * (self.height / 3)
                Line(points=[self.x, y, self.x + self.width, y], width=2)
                
                # Vertical
                x = self.x + i * (self.width / 3)
                Line(points=[x, self.y, x, self.y + self.height], width=2)
            
            # Linhas finas (células)
            Color(0.7, 0.7, 0.7, 1)
            for i in range(1, 9):
                # Horizontal
                y = self.y + i * (self.height / 9)
                Line(points=[self.x, y, self.x + self.width, y], width=0.5)
                
                # Vertical
                x = self.x + i * (self.width / 9)
                Line(points=[x, self.y, x, self.y + self.height], width=0.5)

class TestApp(App):
    def build(self):
        return TestGrid()

if __name__ == '__main__':
    TestApp().run()