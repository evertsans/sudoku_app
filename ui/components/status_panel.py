# Crie ui/components/status_panel.py
from kivy.uix.boxlayout import BoxLayout
from kivymd.uix.label import MDLabel
from kivy.animation import Animation
from kivy.properties import StringProperty

class StatusPanel(BoxLayout):
    """Painel de status animado"""
    
    text = StringProperty("Pronto!")
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.size_hint_y = 0.08
        self.padding = [10, 5]
        
        self.label = MDLabel(
            text=self.text,
            halign='center',
            font_style='Body1'
        )
        self.add_widget(self.label)
    
    def update(self, new_text, type='info'):
        """Atualiza status com animação"""
        self.text = new_text
        
        # Animação de fade
        anim = Animation(opacity=0, duration=0.2) + \
               Animation(opacity=1, duration=0.2)
        anim.start(self.label)
        
        # Cor baseada no tipo
        if type == 'error':
            self.label.theme_text_color = 'Error'
        elif type == 'success':
            self.label.theme_text_color = 'Primary'
        elif type == 'warning':
            self.label.theme_text_color = 'Secondary'
        else:
            self.label.theme_text_color = 'Hint'