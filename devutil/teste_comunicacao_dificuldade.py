# teste_comunicacao_dificuldade.py
from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.label import MDLabel
from kivy.core.window import Window

Window.size = (400, 600)

class MenuScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=40)
        
        layout.add_widget(MDLabel(
            text="Menu - Teste Dificuldade",
            halign='center',
            font_style='H4'
        ))
        
        # Botões de dificuldade
        difficulties = ['Fácil', 'Médio', 'Difícil']
        for diff in difficulties:
            btn = MDRaisedButton(
                text=diff,
                size_hint=(0.8, 0.15),
                pos_hint={'center_x': 0.5}
            )
            btn.difficulty = diff.lower()
            btn.bind(on_press=self.start_game)
            layout.add_widget(btn)
        
        self.add_widget(layout)
    
    def start_game(self, instance):
        difficulty = instance.difficulty
        print(f"📱 Menu → Game: {difficulty}")
        
        # Passa dificuldade para GameScreen
        game_screen = self.manager.get_screen('game')
        game_screen.difficulty = difficulty
        
        # Atualiza label no GameScreen
        if hasattr(game_screen, 'difficulty_label'):
            game_screen.difficulty_label.text = f"Dificuldade: {difficulty}"
        
        # Navega
        self.manager.current = 'game'

class GameScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.difficulty = 'medium'  # Padrão
        self.layout = None
    
    def on_pre_enter(self, *args):
        print(f"🎮 GameScreen recebeu dificuldade: {self.difficulty}")
        
        if not self.layout:
            self.build_ui()
    
    def build_ui(self):
        self.layout = BoxLayout(orientation='vertical', padding=40)
        
        # Label que mostra a dificuldade ATUAL
        self.difficulty_label = MDLabel(
            text=f"Dificuldade: {self.difficulty}",
            halign='center',
            font_style='H5',
            theme_text_color='Primary'
        )
        self.layout.add_widget(self.difficulty_label)
        
        # Botão para voltar ao menu
        btn_back = MDRaisedButton(
            text="Voltar ao Menu",
            size_hint=(0.6, 0.15),
            pos_hint={'center_x': 0.5},
            on_press=self.go_to_menu
        )
        self.layout.add_widget(btn_back)
        
        self.add_widget(self.layout)
    
    def go_to_menu(self, instance):
        print("↩️ Voltando ao menu...")
        self.manager.current = 'menu'

class TestApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Light"
        
        sm = ScreenManager()
        sm.add_widget(MenuScreen(name='menu'))
        sm.add_widget(GameScreen(name='game'))
        
        return sm
    
    def on_start(self):
        print("=" * 50)
        print("TESTE DE COMUNICAÇÃO ENTRE TELAS")
        print("=" * 50)
        print("1. Clique em uma dificuldade no menu")
        print("2. Veja se aparece no GameScreen")
        print("3. Volte ao menu e escolha outra")
        print("=" * 50)

if __name__ == '__main__':
    TestApp().run()