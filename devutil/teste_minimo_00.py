# teste_minimo.py
from kivymd.app import MDApp
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.label import MDLabel
from kivy.uix.boxlayout import BoxLayout

class TestApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Light"
        self.theme_cls.primary_palette = "Blue"
        
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        label = MDLabel(
            text="Teste KivyMD",
            halign="center",
            font_style="H5"
        )
        
        button = MDRaisedButton(
            text="Clique aqui",
            size_hint=(0.5, 0.2),
            pos_hint={"center_x": 0.5}
        )
        
        layout.add_widget(label)
        layout.add_widget(button)
        return layout

if __name__ == '__main__':
    TestApp().run()