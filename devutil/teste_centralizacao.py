# teste_centralizacao.py
from kivymd.app import MDApp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.label import Label
from kivy.core.window import Window

Window.size = (400, 600)

class TestApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Light"
        
        # Layout principal
        main = BoxLayout(orientation='vertical', spacing=5)
        
        # Cabeçalho (simulado)
        main.add_widget(Label(
            text="Cabeçalho",
            size_hint_y=0.06,
            font_size=16
        ))
        
        # ÁREA DA GRADE CENTRALIZADA
        grade_area = AnchorLayout(
            anchor_x='center',
            anchor_y='center',
            size_hint_y=0.74
        )
        
        # Grade simulada (quadrado)
        grade = Label(
            text="[GRADE SUDOKU]",
            size_hint=(None, None),
            size=(300, 300),
            font_size=20,
            color=(0, 0, 0, 1),
            bold=True
        )
        
        grade_area.add_widget(grade)
        main.add_widget(grade_area)
        
        # Controles (simulado)
        controls = BoxLayout(size_hint_y=0.12)
        controls.add_widget(Label(text="[BOTÕES]", font_size=14))
        main.add_widget(controls)
        
        # Status (simulado)
        main.add_widget(Label(
            text="Status: Grade centralizada!",
            size_hint_y=0.08,
            font_size=12
        ))
        
        return main

if __name__ == '__main__':
    TestApp().run()