from kivy.graphics import Color, Rectangle
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import ListProperty, NumericProperty

class GradientWidget(Widget):
    """Widget com fundo gradiente"""
    
    color1 = ListProperty([0.2, 0.4, 0.6, 1])
    color2 = ListProperty([0.6, 0.8, 1, 1])
    angle = NumericProperty(90)  # 0 = horizontal, 90 = vertical
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(pos=self.update_gradient, 
                  size=self.update_gradient,
                  color1=self.update_gradient,
                  color2=self.update_gradient,
                  angle=self.update_gradient)
    
    def update_gradient(self, *args):
        """Desenha o gradiente no canvas"""
        self.canvas.before.clear()
        
        with self.canvas.before:
            if self.angle == 90:  # Gradiente VERTICAL
                # Metade superior (cor2)
                Color(*self.color2)
                Rectangle(pos=(self.x, self.y + self.height/2), 
                         size=(self.width, self.height/2))
                
                # Metade inferior (cor1)
                Color(*self.color1)
                Rectangle(pos=(self.x, self.y), 
                         size=(self.width, self.height/2))
            
            elif self.angle == 0:  # Gradiente HORIZONTAL
                # Metade direita (cor2)
                Color(*self.color2)
                Rectangle(pos=(self.x + self.width/2, self.y), 
                         size=(self.width/2, self.height))
                
                # Metade esquerda (cor1)
                Color(*self.color1)
                Rectangle(pos=(self.x, self.y), 
                         size=(self.width/2, self.height))
            
            else:  # Gradiente diagonal simplificado
                # Desenha um gradiente simples de 4 partes
                Color(*self.color1)
                Rectangle(pos=self.pos, size=self.size)
                
                # Sobreposição com transparência para efeito
                Color(self.color2[0], self.color2[1], self.color2[2], 0.3)
                Rectangle(pos=(self.x + self.width/4, self.y + self.height/4), 
                         size=(self.width/2, self.height/2))

class GradientLayout(BoxLayout):
    """BoxLayout com fundo gradiente"""
    
    color1 = ListProperty([0.2, 0.4, 0.6, 1])
    color2 = ListProperty([0.6, 0.8, 1, 1])
    angle = NumericProperty(90)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Cria o widget gradiente
        self.gradient = GradientWidget(
            color1=self.color1,
            color2=self.color2,
            angle=self.angle
        )
        
        # Liga as propriedades
        self.bind(pos=self._update_gradient_pos,
                  size=self._update_gradient_size,
                  color1=self._update_gradient_colors,
                  color2=self._update_gradient_colors,
                  angle=self._update_gradient_angle)
        
        # Adiciona o gradiente ao canvas
        self.bind(pos=self._redraw, size=self._redraw)
        self._redraw()
    
    def _update_gradient_pos(self, *args):
        self.gradient.pos = self.pos
    
    def _update_gradient_size(self, *args):
        self.gradient.size = self.size
    
    def _update_gradient_colors(self, *args):
        self.gradient.color1 = self.color1
        self.gradient.color2 = self.color2
    
    def _update_gradient_angle(self, *args):
        self.gradient.angle = self.angle
    
    def _redraw(self, *args):
        """Redesenha o gradiente"""
        self.canvas.before.clear()
        with self.canvas.before:
            self.gradient.update_gradient()