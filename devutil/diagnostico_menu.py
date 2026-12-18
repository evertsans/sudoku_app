# diagnostico_menu.py
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

class MenuScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout()
        layout.add_widget(Button(text='Menu Screen'))
        self.add_widget(layout)

class GameScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout()
        
        btn = Button(text='Ir para Menu')
        btn.bind(on_press=self.go_to_menu)
        
        layout.add_widget(btn)
        self.add_widget(layout)
    
    def go_to_menu(self, instance):
        print("DEBUG:")
        print(f"self.manager = {self.manager}")
        print(f"self.parent = {self.parent}")
        
        if self.manager:
            self.manager.current = 'menu'
        else:
            print("ERRO: self.manager é None!")

class TestApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(MenuScreen(name='menu'))
        sm.add_widget(GameScreen(name='game'))
        return sm

if __name__ == '__main__':
    TestApp().run()