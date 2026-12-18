# teste_game_screen.py
from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.label import MDLabel

class GameScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=40)
        
        layout.add_widget(MDLabel(
            text="GameScreen Test",
            halign="center"
        ))
        
        btn = MDRaisedButton(text='Teste', on_press=self.on_button_press)
        layout.add_widget(btn)
        
        self.add_widget(layout)
    
    def on_button_press(self, instance):
        print("Botão pressionado! GameScreen funciona!")

class TestApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Light"
        sm = ScreenManager()
        sm.add_widget(GameScreen(name='game'))
        return sm

if __name__ == '__main__':
    TestApp().run()