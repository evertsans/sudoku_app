# teste_animacoes_corrigido.py
from kivymd.app import MDApp
from kivy.uix.boxlayout import BoxLayout
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.label import MDLabel
from kivy.animation import Animation
from kivy.core.window import Window
from kivy.uix.widget import Widget

Window.size = (400, 400)

class TestApp(MDApp):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=30, spacing=20)
        
        self.label = MDLabel(
            text="🎮 Teste de Animações",
            halign='center',
            font_style='H5'
        )
        
        # Botão 1: Pular (animação de posição)
        btn1 = MDRaisedButton(
            text="🚀 PULAR",
            md_bg_color=(0.2, 0.6, 0.8, 1)
        )
        btn1.bind(on_press=self.jump)
        
        # Botão 2: Piscar (animação de opacidade)
        btn2 = MDRaisedButton(
            text="💡 PISCAR",
            md_bg_color=(0.8, 0.6, 0.2, 1)
        )
        btn2.bind(on_press=self.blink)
        
        # Botão 3: Crescer (animação de tamanho)
        btn3 = MDRaisedButton(
            text="📏 CRESCER",
            md_bg_color=(0.2, 0.7, 0.3, 1)
        )
        btn3.bind(on_press=self.grow)
        
        # Botão 4: Tremer (animação de posição)
        btn4 = MDRaisedButton(
            text="😵 TREMER",
            md_bg_color=(0.8, 0.3, 0.3, 1)
        )
        btn4.bind(on_press=self.shake)
        
        layout.add_widget(self.label)
        layout.add_widget(btn1)
        layout.add_widget(btn2)
        layout.add_widget(btn3)
        layout.add_widget(btn4)
        
        return layout
    
    def jump(self, instance):
        """Animação de pular"""
        orig_y = instance.y
        anim = Animation(y=orig_y + 50, duration=0.2) + \
               Animation(y=orig_y, duration=0.2)
        anim.start(instance)
    
    def blink(self, instance):
        """Animação de piscar"""
        anim = Animation(opacity=0.3, duration=0.1) + \
               Animation(opacity=1, duration=0.1)
        anim.repeat = 5
        anim.start(instance)
    
    def grow(self, instance):
        """Animação de crescer"""
        orig_size = instance.size
        anim = Animation(size=(orig_size[0]*1.2, orig_size[1]*1.2), duration=0.2) + \
               Animation(size=orig_size, duration=0.2)
        anim.start(instance)
    
    def shake(self, instance):
        """Animação de tremer"""
        orig_x = instance.x
        anim = Animation(x=orig_x + 10, duration=0.05) + \
               Animation(x=orig_x - 10, duration=0.05) + \
               Animation(x=orig_x, duration=0.05)
        anim.repeat = 3
        anim.start(instance)

if __name__ == '__main__':
    TestApp().run()