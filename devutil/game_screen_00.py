# ui/game_screen.py CORRIGIDO
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.label import MDLabel
from ui.components.sudoku_grid import SudokuGrid

class GameScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        layout = BoxLayout(orientation='vertical')
        
        # Adiciona grade (se tiver o componente)
        try:
            self.grid = SudokuGrid()
            layout.add_widget(self.grid)
        except:
            layout.add_widget(MDLabel(text="Grade Sudoku", halign='center'))
        
        # Adiciona botões
        button_layout = BoxLayout(size_hint_y=0.2, spacing=10)
        
        # Botões com métodos correspondentes
        button_layout.add_widget(
            MDRaisedButton(text='Verificar', on_press=self.check_solution)
        )
        button_layout.add_widget(
            MDRaisedButton(text='Dica', on_press=self.give_hint)
        )
        button_layout.add_widget(
            MDRaisedButton(text='Novo Jogo', on_press=self.new_game)
        )
        
        layout.add_widget(button_layout)
        self.add_widget(layout)
    
    # 🔥 ADICIONE ESTES MÉTODOS FALTANTES:
    
    def check_solution(self, instance):
        """Verifica se a solução está correta"""
        print("Verificando solução...")
        # Implemente a lógica aqui
    
    def give_hint(self, instance):
        """Fornece uma dica ao jogador"""
        print("Dica solicitada...")
        # Implemente a lógica aqui
    
    def new_game(self, instance):
        """Inicia um novo jogo"""
        print("Novo jogo...")
        # Implemente a lógica aqui