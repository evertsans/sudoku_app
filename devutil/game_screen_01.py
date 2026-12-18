# ui/game_screen.py SIMPLIFICADO
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button  # ← Usa Button normal do Kivy
from kivy.uix.label import Label    # ← Usa Label normal do Kivy
# NÃO importa widgets KivyMD aqui

class GameScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Layout simples com widgets Kivy normais
        layout = BoxLayout(orientation='vertical', padding=20)
        
        layout.add_widget(Label(
            text='Sudoku Game',
            font_size=24,
            size_hint_y=0.3
        ))
        
        # Botões Kivy normais (funcionam sem MDApp)
        btn_check = Button(text='Verificar')
        btn_check.bind(on_press=self.check_solution)
        
        btn_hint = Button(text='Dica')
        btn_hint.bind(on_press=self.give_hint)
        
        btn_new = Button(text='Novo Jogo')
        btn_new.bind(on_press=self.new_game)
        
        layout.add_widget(btn_check)
        layout.add_widget(btn_hint)
        layout.add_widget(btn_new)
        
        self.add_widget(layout)
    
    def check_solution(self, instance):
        print("Verificando solução...")
    
    def give_hint(self, instance):
        print("Dica solicitada...")
    
    def new_game(self, instance):
        print("Novo jogo...")