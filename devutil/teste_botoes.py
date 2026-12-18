# teste_botoes.py
from kivymd.app import MDApp
from kivy.uix.boxlayout import BoxLayout
from kivymd.uix.button import MDRaisedButton
from kivy.core.window import Window

Window.size = (450, 650)

class TestApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Light"
        
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        # Simula a grade (espaço reservado)
        from kivy.uix.label import Label
        layout.add_widget(Label(
            text="[ÁREA DA GRADE SUDOKU]",
            font_size=20,
            size_hint_y=0.7
        ))
        
        # CONTROLES (Opção 1 - Recomendada)
        controls = BoxLayout(size_hint_y=0.18, spacing=15, padding=[15, 10, 15, 10])
        
        btn1 = MDRaisedButton(
            text='✅ VERIFICAR',
            md_bg_color=(0.2, 0.7, 0.3, 1),
            font_size='16sp',
            bold=True
        )
        
        btn2 = MDRaisedButton(
            text='💡 DICA',
            md_bg_color=(0.2, 0.5, 0.8, 1),
            font_size='16sp',
            bold=True
        )
        
        btn3 = MDRaisedButton(
            text='🔄 NOVO',
            md_bg_color=(1, 0.6, 0.2, 1),
            font_size='16sp',
            bold=True
        )
        
        btn4 = MDRaisedButton(
            text='🏠 MENU',
            md_bg_color=(0.6, 0.2, 0.8, 1),
            font_size='16sp',
            bold=True
        )
        
        controls.add_widget(btn1)
        controls.add_widget(btn2)
        controls.add_widget(btn3)
        controls.add_widget(btn4)
        
        layout.add_widget(controls)
        
        # Status
        from kivymd.uix.label import MDLabel
        layout.add_widget(MDLabel(
            text="Teste os botões!",
            halign='center',
            theme_text_color='Secondary',
            size_hint_y=0.08
        ))
        
        return layout

if __name__ == '__main__':
    TestApp().run()