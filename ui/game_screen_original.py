# ui/game_screen.py - VERSÃO FINAL
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.label import MDLabel
from ui.components.sudoku_grid import SudokuGrid
from sudoku.generator import SudokuGenerator
from kivy.uix.anchorlayout import AnchorLayout
from kivy.animation import Animation
from kivymd.color_definitions import colors
import random

class GameScreen(Screen):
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
    
    def on_pre_enter(self, *args):
        """Chamado quando a tela está prestes a aparecer"""
        print(f"\n🎮 GameScreen - Dificuldade: {self.difficulty}")
        
        if not self.initialized:
            print("🔧 Inicializando interface...")
            self.build_ui()
            self.initialized = True
        
        # Carrega puzzle
        self.load_new_puzzle()

    def on_enter(self, *args):
        """Animação quando a tela aparece"""
        # Animação de fade in
        if self.layout:
            self.layout.opacity = 0
            anim = Animation(opacity=1, duration=0.5)
            anim.start(self.layout)    
    
    def build_ui(self):
        """Constrói a interface - VERIFICA self.layout ANTES de usar"""
        print("Construindo interface...")
        
        # 1. CRIA o layout primeiro
        self.layout = BoxLayout(orientation='vertical', spacing=0)
        
        # 2. Cabeçalho
        header = BoxLayout(size_hint_y=0.06, padding=[0, 5, 0, 0])
        self.difficulty_label = MDLabel(
            text=f"Dificuldade: {self.difficulty}",
            halign='center',
            font_style='H5'
        )
        header.add_widget(self.difficulty_label)
        self.layout.add_widget(header)  # Agora self.layout NÃO é None!
        
        # 3. Container para a grade
        grade_area = AnchorLayout(
            anchor_x='center',
            anchor_y='center',
            size_hint_y=0.74,  # 74% da tela
            padding=[15, 0, 15, 0]
        )

        grade_container = BoxLayout(
        size_hint=(None, None),
        size=(400, 400),  # Tamanho fixo ou proporcional
        padding=[2, 2, 2, 2]
    )
    
        self.grid = SudokuGrid()
        grade_container.add_widget(self.grid)
    
        grade_area.add_widget(grade_container)
        self.layout.add_widget(grade_area)


        
        
        # 4. Controles
        controls = BoxLayout(
            size_hint_y=0.12, 
            spacing=2, 
            padding=[10, 5, 10, 5]
        )

        primary_color = self.theme_cls.primary_color
        accent_color = self.theme_cls.accent_color
        
        buttons = [
        ('✅ Verificar', (0.2, 0.7, 0.3, 1), self.check_solution),     # Verde fixo
        ('💡 Dica', (0.2, 0.5, 0.8, 1), self.give_hint),                 # Azul fixo
        ('🔄 Novo', primary_color, self.new_game),                      # Cor do tema
        ('🏠 Menu', accent_color, self.go_to_menu)                      # Cor de destaque
        ]
        
        
        # Botão Verificar
        btn_check = MDRaisedButton(
            size_hint= (0.25, 1),
            text='Verificar',
            md_bg_color=(0.2, 0.7, 0.3, 1),
            font_size='13sp',

            # Efeitos adicionais
            ripple_color=(1, 1, 1, 0.3),  # Cor do efeito ripple (onda)
            elevation=4,                    # Sombra (0-12)
            elevation_raised=8
        )

        btn_check.bind(on_press=self.check_solution)
        
        # Botão Dica
        btn_hint = MDRaisedButton(
            size_hint= (0.25, 1),            
            text='Dica',
            md_bg_color=(0.2, 0.5, 0.8, 1),
            font_size='13sp',

            # Efeitos adicionais
            ripple_color=(1, 1, 1, 0.3),  # Cor do efeito ripple (onda)
            elevation=4,                    # Sombra (0-12)
            elevation_raised=8
        )

        btn_hint.bind(on_press=self.give_hint)
        
        # Botão Novo
        btn_new = MDRaisedButton(
            size_hint= (0.25, 1),
            text='Novo',
            md_bg_color=(1, 0.6, 0.2, 1),
            font_size='13sp',

            # Efeitos adicionais
            ripple_color=(1, 1, 1, 0.3),  # Cor do efeito ripple (onda)
            elevation=4,                    # Sombra (0-12)
            elevation_raised=8
        )
        btn_new.bind(on_press=self.new_game)
        
        # Botão Menu
        btn_menu = MDRaisedButton(
            size_hint= (0.25, 1),
            text='Menu',
            md_bg_color=(0.6, 0.2, 0.8, 1),
            font_size='13sp',

            # Efeitos adicionais
            ripple_color=(1, 1, 1, 0.3),  # Cor do efeito ripple (onda)
            elevation=4,                    # Sombra (0-12)
            elevation_raised=8
        )

        btn_menu.bind(on_press=self.go_to_menu)
        
        controls.add_widget(btn_check)
        controls.add_widget(btn_hint)
        controls.add_widget(btn_new)
        controls.add_widget(btn_menu)
        
        self.layout.add_widget(controls)  # Agora seguro!
        
        # 5. Status
        self.status_label = MDLabel(
            text="Preencha o Sudoku!",
            halign='center',
            size_hint_y=0.07,
            padding=[0, 5, 0, 5]
        )
        self.layout.add_widget(self.status_label)
        
        # 6. FINALMENTE adiciona o layout à tela
        self.add_widget(self.layout)
        print("✅ Interface construída com grade centralizada!")
    
    def load_new_puzzle(self):
        """Carrega novo puzzle - SÓ chama se interface estiver pronta"""
        print(f"🎲 Carregando puzzle {self.difficulty}...")
        
        # Verifica se a grade foi inicializada
        if not self.grid:
            print("⚠️ Grade não inicializada ainda")
            return
        
        try:
            self.current_puzzle, self.solution = self.generator.generate(self.difficulty)
            self.grid.load_puzzle(self.current_puzzle)
            
            if self.difficulty_label:
                self.difficulty_label.text = f"Dificuldade: {self.difficulty.capitalize()}"
            
            if self.status_label:
                self.status_label.text = f"Puzzle {self.difficulty} carregado!"
            
            print(f"✅ Puzzle carregado")
            
        except Exception as e:
            print(f"❌ Erro: {e}")
            if self.status_label:
                self.status_label.text = "Erro ao carregar"
    
    def load_fallback_puzzle(self):
        """Carrega puzzle de exemplo em caso de erro"""
        example = [
            5, 3, 0, 0, 7, 0, 0, 0, 0,
            6, 0, 0, 1, 9, 5, 0, 0, 0,
            0, 9, 8, 0, 0, 0, 0, 6, 0,
            8, 0, 0, 0, 6, 0, 0, 0, 3,
            4, 0, 0, 8, 0, 3, 0, 0, 1,
            7, 0, 0, 0, 2, 0, 0, 0, 6,
            0, 6, 0, 0, 0, 0, 2, 8, 0,
            0, 0, 0, 4, 1, 9, 0, 0, 5,
            0, 0, 0, 0, 8, 0, 0, 7, 9
        ]
        self.grid.load_puzzle(example)
        self.status_label.text = "Puzzle de exemplo carregado"
        print("⚠️ Usando puzzle de exemplo")
    
    def check_solution(self, instance):
        """Verifica a solução atual"""
        print("\n🔍 Verificando solução...")
        
        if not self.solution:
            self.status_label.text = "❌ Nenhuma solução carregada"
            return
        
        current = self.grid.get_current_state()
        empty = current.count(0)
        
        if empty > 0:
            self.status_label.text = f"⏳ Faltam {empty} células!"
            print(f"   Células vazias: {empty}")

            anim = Animation(font_size='18sp', duration=0.2) + \
                   Animation(font_size='14sp', duration=0.2)
            anim.start(self.status_label)

            return
        
        if current == self.solution:
            self.status_label.text = "🎉 PARABÉNS! Solução CORRETA!"
            print("   ✅ Solução correta!")
        else:
            self.status_label.text = "❌ Solução incorreta!"
            print("   ❌ Solução incorreta")
            self._shake_grid()

    
    def give_hint(self, instance):
        """Fornece uma dica"""
        print("\n💡 Fornecendo dica...")
        
        if not self.solution:
            self.status_label.text = "❌ Nenhuma solução carregada"
            return
        
        current = self.grid.get_current_state()
        empty_indices = [i for i, v in enumerate(current) if v == 0]
        
        if not empty_indices:
            self.status_label.text = "✅ Tabuleiro completo!"
            return
        
        # Escolhe célula aleatória vazia
        idx = random.choice(empty_indices)
        correct_value = self.solution[idx]
        
        # Preenche a dica
        self.grid.cells[idx].text = str(correct_value)
        self.grid.cells[idx].foreground_color = (0, 0.5, 0, 1)  # Verde
        
        # Converte índice para coordenadas humanas (1-9, 1-9)
        row = idx // 9 + 1
        col = idx % 9 + 1
        
        self.status_label.text = f"💡 Dica: ({row}, {col}) = {correct_value}"
        print(f"   Dica: célula ({row}, {col}) = {correct_value}")
    
    def new_game(self, instance):
        """Gera um novo jogo com a MESMA dificuldade"""
        print(f"\n🔄 Novo jogo solicitado ({self.difficulty})")
        self.load_new_puzzle()
    
    def go_to_menu(self, instance):
        """Volta ao menu principal"""
        print("\n🏠 Voltando ao menu...")
        self.manager.current = 'menu'

    def _celebrate_animation(self):
        """Animação de celebração"""
        # Piscar a grade
        anim = Animation(opacity=0.5, duration=0.1) + \
               Animation(opacity=1, duration=0.1)
        anim.repeat = 5
        anim.start(self.grid)
    
    def _shake_grid(self):
        """Animação de tremor para erro"""
        orig_x = self.grid.x
        anim = Animation(x=orig_x + 5, duration=0.05) + \
               Animation(x=orig_x - 5, duration=0.05) + \
               Animation(x=orig_x, duration=0.05)
        anim.start(self.grid)