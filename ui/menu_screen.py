# ui/menu_screen.py - VERSÃO FINAL COM FUNDO SÓLIDO
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.label import MDLabel

from sudoku.generator import SudokuGenerator

class MenuScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.initialized = False
        self.difficulty = 'medium'
        self.generator = SudokuGenerator()
        self.current_puzzle = None
        self.solution = None
    
        # INICIALIZA layout como None
        self.layout = None
        self.grid = None
        self.status_label = None
        self.difficulty_label = None
    
        # NOVOS ATRIBUTOS PARA SALVAMENTO
        from sudoku.data_manager import DataManager
        from kivy.clock import Clock
    
        self.data_manager = DataManager()
        self.elapsed_time = 0
        self.timer = None
        self.hints_used = 0
    
    def build_ui(self):
        """Constrói a interface com fundo sólido"""
        
        # Layout principal
        layout = BoxLayout(orientation='vertical', padding=40, spacing=20)
        
        # Título
        title = MDLabel(
            text='🎮 SUDOKU',
            halign='center',
            font_style='H2',
            theme_text_color='Custom',
            text_color=(1, 1, 1, 1),  # Branco
            size_hint_y=0.3
        )
        layout.add_widget(title)
        
        # Subtítulo
        subtitle = MDLabel(
            text='Escolha a dificuldade:',
            halign='center',
            theme_text_color='Custom',
            text_color=(0.9, 0.9, 1, 1),  # Azul claro
            size_hint_y=0.1
        )
        layout.add_widget(subtitle)
        
        # Botões de dificuldade
        difficulties = [
            ('😊 FÁCIL', 'easy', (0.2, 0.8, 0.3, 1)),     # Verde
            ('😐 MÉDIO', 'medium', (1, 0.7, 0.2, 1)),      # Laranja
            ('😰 DIFÍCIL', 'hard', (1, 0.3, 0.3, 1)),      # Vermelho
            ('🤯 EXPERT', 'expert', (0.7, 0.2, 0.8, 1))    # Roxo
        ]
        
        for text, key, color in difficulties:
            btn = MDRaisedButton(
                text=text,
                size_hint=(0.8, 0.12),
                pos_hint={'center_x': 0.5},
                md_bg_color=color,
                font_size='18sp',
                font_name='Roboto-Bold',
                on_release=lambda x, k=key: self.start_game(k)
            )
            layout.add_widget(btn)
        
        # Botão sair
        btn_exit = MDRaisedButton(
            text='🚪 SAIR',
            size_hint=(0.4, 0.08),
            pos_hint={'center_x': 0.5},
            md_bg_color=(0.3, 0.3, 0.3, 0.9),
            font_size='16sp',
            on_release=self.exit_app
        )
        layout.add_widget(btn_exit)
        
        # Versão
        version = MDLabel(
            text='v1.0.0',
            halign='center',
            theme_text_color='Custom',
            text_color=(0.8, 0.8, 0.8, 0.8),
            size_hint_y=0.05
        )
        layout.add_widget(version)
        
        self.add_widget(layout)
    
    def start_game(self, difficulty):
        print(f"\n🎮 Iniciando jogo: {difficulty}")
        game_screen = self.manager.get_screen('game')
        game_screen.difficulty = difficulty
        self.manager.current = 'game'
    
    def exit_app(self, instance):
        print("\n👋 Até logo!")
        import os
        os._exit(0)