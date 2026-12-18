# teste_menu_navegacao.py
from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


class MenuScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation="vertical")
        layout.add_widget(Label(text="Menu"))

        btn = Button(text="Ir para Jogo")
        btn.bind(on_press=self.go_to_game)
        layout.add_widget(btn)

        self.add_widget(layout)

    def go_to_game(self, instance):
        print("Indo para o jogo...")
        self.manager.current = "game"


class GameScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation="vertical")
        layout.add_widget(Label(text="Jogo Sudoku"))

        btn = Button(text="Voltar ao Menu")
        btn.bind(on_press=self.go_to_menu)
        layout.add_widget(btn)

        self.add_widget(layout)

    def go_to_menu(self, instance):
        print("Voltando ao menu...")
        self.manager.current = "menu"


class TestApp(MDApp):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(MenuScreen(name="menu"))
        sm.add_widget(GameScreen(name="game"))
        return sm


if __name__ == "__main__":
    TestApp().run()
