# ui/game_screen.py - VERSÃO SEM ANIMAÇÕES
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.label import MDLabel
from ui.components.sudoku_grid import SudokuGrid
from sudoku.generator import SudokuGenerator
from kivy.uix.anchorlayout import AnchorLayout
from kivymd.app import MDApp
from sudoku.data_manager import DataManager
from kivy.clock import Clock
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
        
        # Atributos para salvamento
        self.data_manager = DataManager()
        self.elapsed_time = 0
        self.timer = None
        self.hints_used = 0
    
    def on_pre_enter(self, *args):
        """Chamado quando a tela está prestes a aparecer"""
        print(f"\n🎮 GameScreen - Dificuldade: {self.difficulty}")
        
        if not self.initialized:
            print("🔧 Inicializando interface...")
            self.build_ui()
            self.initialized = True
        
        # Carrega puzzle
        self.load_new_puzzle()
        self.start_timer()
    
    def start_timer(self):
        """Inicia o contador de tempo"""
        self.elapsed_time = 0
        if self.timer:
            self.timer.cancel()
        self.timer = Clock.schedule_interval(self.update_timer, 1)
    
    def update_timer(self, dt):
        """Atualiza o timer a cada segundo"""
        self.elapsed_time += 1
    
    def build_ui(self):
        """Constrói a interface - SEM ANIMAÇÕES"""
        print("Construindo interface...")
        
        # 1. OBTÉM AS CORES DO TEMA
        app = MDApp.get_running_app()
        if app:
            primary_color = app.theme_cls.primary_color
            accent_color = app.theme_cls.accent_color
        else:
            primary_color = (0.2, 0.6, 0.8, 1)
            accent_color = (0.9, 0.5, 0.2, 1)
        
        # 2. CRIA o layout
        self.layout = BoxLayout(orientation='vertical', spacing=0)
        
        # 3. Cabeçalho
        header = BoxLayout(size_hint_y=0.06, padding=[0, 5, 0, 0])
        self.difficulty_label = MDLabel(
            text=f"Dificuldade: {self.difficulty}",
            halign='center',
            font_style='H5',
            theme_text_color='Primary'
        )
        header.add_widget(self.difficulty_label)
        self.layout.add_widget(header)
        
        # 4. Grade
        grade_area = AnchorLayout(
            anchor_x='center',
            anchor_y='center',
            size_hint_y=0.64,
            padding=[10, 0, 10, 0]
        )
        
        self.grid = SudokuGrid()
        grade_area.add_widget(self.grid)
        self.layout.add_widget(grade_area)
        
        # 5. Controles - Primeira linha
        controls = BoxLayout(
            orientation='vertical',
            size_hint_y=0.24, 
            spacing=2, 
            padding=[10, 5, 10, 5]
        )
        
        # Linha 1: Verificar, Dica, Novo, Menu
        line1 = BoxLayout(size_hint_y=0.5, spacing=2)
        
        btn_check = MDRaisedButton(
            size_hint=(0.25, 1),
            text='✅ Verificar',
            md_bg_color=(0.2, 0.7, 0.3, 1),
            font_size='12sp'
        )
        btn_check.bind(on_press=self.check_solution)
        
        btn_hint = MDRaisedButton(
            size_hint=(0.25, 1),
            text='💡 Dica',
            md_bg_color=(0.2, 0.5, 0.8, 1),
            font_size='12sp'
        )
        btn_hint.bind(on_press=self.give_hint)
        
        btn_new = MDRaisedButton(
            size_hint=(0.25, 1),
            text='🔄 Novo',
            md_bg_color=primary_color,
            font_size='12sp'
        )
        btn_new.bind(on_press=self.new_game)
        
        btn_menu = MDRaisedButton(
            size_hint=(0.25, 1),
            text='🏠 Menu',
            md_bg_color=accent_color,
            font_size='12sp'
        )
        btn_menu.bind(on_press=self.go_to_menu)
        
        line1.add_widget(btn_check)
        line1.add_widget(btn_hint)
        line1.add_widget(btn_new)
        line1.add_widget(btn_menu)
        
        # Linha 2: Salvar, Carregar, Histórico
        line2 = BoxLayout(size_hint_y=0.5, spacing=2)
        
        # Verifica se há jogo salvo
        saved_game = self.data_manager.load_saved_game()
        
        btn_save = MDRaisedButton(
            size_hint=(0.33, 1),
            text='💾 Salvar',
            md_bg_color=(0.5, 0.5, 0.5, 1),
            font_size='12sp'
        )
        btn_save.bind(on_press=self.save_current_game)
        
        btn_load = MDRaisedButton(
            size_hint=(0.33, 1),
            text='📂 Carregar',
            md_bg_color=(0.5, 0.5, 0.5, 1),
            font_size='12sp'
        )
        btn_load.bind(on_press=self.load_saved_game)
        
        btn_history = MDRaisedButton(
            size_hint=(0.34, 1),
            text='📊 Histórico',
            md_bg_color=(0.5, 0.5, 0.5, 1),
            font_size='12sp'
        )
        btn_history.bind(on_press=self.show_history)
        
        # Desabilita botão carregar se não houver jogo salvo
        if not saved_game:
            btn_load.disabled = True
            btn_load.md_bg_color = (0.3, 0.3, 0.3, 1)
        
        line2.add_widget(btn_save)
        line2.add_widget(btn_load)
        line2.add_widget(btn_history)
        
        controls.add_widget(line1)
        controls.add_widget(line2)
        
        self.layout.add_widget(controls)
        
        # 6. Status
        self.status_label = MDLabel(
            text="Preencha o Sudoku!",
            halign='center',
            size_hint_y=0.06,
            padding=[0, 5, 0, 5],
            theme_text_color='Secondary'
        )
        self.layout.add_widget(self.status_label)
        
        self.add_widget(self.layout)
        print("✅ Interface construída com sucesso!")
    
    def load_new_puzzle(self):
        """Carrega novo puzzle"""
        print(f"🎲 Carregando puzzle {self.difficulty}...")
        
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
            self.load_fallback_puzzle()
    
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
        """Verifica a solução - SEM ANIMAÇÕES"""
        print("\n🔍 Verificando solução...")
        
        if not self.solution:
            self.status_label.text = "❌ Nenhuma solução carregada"
            return
        
        current = self.grid.get_current_state()
        empty = current.count(0)
        
        if empty > 0:
            self.status_label.text = f"⏳ Faltam {empty} células!"
            return
        
        if current == self.solution:
            self.status_label.text = "🎉 PARABÉNS! Solução CORRETA!"
            # Registrar no histórico
            self.on_complete()
        else:
            self.status_label.text = "❌ Solução incorreta!"
    
    def give_hint(self, instance):
        """Fornece uma dica - SEM ANIMAÇÕES"""
        print("\n💡 Fornecendo dica...")
        
        if not self.solution:
            self.status_label.text = "❌ Nenhuma solução carregada"
            return
        
        current = self.grid.get_current_state()
        empty_indices = [i for i, v in enumerate(current) if v == 0]
        
        if not empty_indices:
            self.status_label.text = "✅ Tabuleiro completo!"
            return
        
        idx = random.choice(empty_indices)
        correct_value = self.solution[idx]
        
        # Preenche a dica
        self.grid.cells[idx].text = str(correct_value)
        self.grid.cells[idx].foreground_color = (0, 0.5, 0, 1)
        
        self.hints_used += 1
        
        row = idx // 9 + 1
        col = idx % 9 + 1
        self.status_label.text = f"💡 Dica: ({row}, {col}) = {correct_value}"
        print(f"   Dica: célula ({row}, {col}) = {correct_value}")
        print(f"   Total de dicas usadas: {self.hints_used}")
    
    def new_game(self, instance):
        """Gera um novo jogo com a MESMA dificuldade"""
        print(f"\n🔄 Novo jogo solicitado ({self.difficulty})")
        self.elapsed_time = 0
        self.hints_used = 0
        self.load_new_puzzle()
    
    def go_to_menu(self, instance):
        """Volta ao menu principal"""
        print("\n🏠 Voltando ao menu...")
        if self.timer:
            self.timer.cancel()
        self.manager.current = 'menu'
    
    def save_current_game(self, instance):
        """Salva o jogo atual"""
        print("\n💾 Salvando jogo...")
    
        # Obtém estado atual (valores do usuário + fixos)
        current_state = self.grid.get_current_state()
    
        # Salva APENAS o estado (as células fixas são recriadas ao carregar)
        success = self.data_manager.save_game(
            puzzle = self.current_puzzle,      # Puzzle original (define células fixas)
            solution = self.solution,          # Solução
            user_state = current_state,        # Estado atual (com valores do usuário)
            difficulty = self.difficulty,
            elapsed_time=self.elapsed_time
        )
    
        if success:
            self.status_label.text = "✅ Jogo salvo com sucesso!"
        else:
            self.status_label.text = "❌ Erro ao salvar jogo"
    
    def load_saved_game(self, instance):
        """Carrega o jogo salvo"""
        print("\n📂 Carregando jogo salvo...")
    
        saved = self.data_manager.load_saved_game()
    
        if saved:
            # Restaura dados
            self.difficulty = saved['difficulty']
            self.current_puzzle = saved['puzzle']      # Puzzle original (células fixas)
            self.solution = saved['solution']
            self.elapsed_time = saved.get('elapsed_time', 0)
        
            # 1. Primeiro carrega o puzzle original (define células fixas)
            self.grid.load_puzzle(self.current_puzzle)
        
            # 2. Depois aplica o estado salvo do usuário
            user_state = saved.get('user_state', [])
            
            if user_state:
                self.grid.load_user_state(user_state)
        
                # Atualiza UI
                self.difficulty_label.text = f"Dificuldade: {self.difficulty.capitalize()}"
                self.status_label.text = f"✅ Jogo carregado de {saved['saved_at']}"
        
                print(f"✅ Jogo carregado (dificuldade: {self.difficulty})")
            else:
                self.status_label.text = "❌ Nenhum jogo salvo encontrado"
    
    def show_history(self, instance):
        """Mostra histórico de jogos"""
        print("\n📊 Carregando histórico...")
        
        history = self.data_manager.load_history()
        stats = self.data_manager.get_game_stats()
        
        if not history:
            self.status_label.text = "📊 Nenhum histórico encontrado"
            return
        
        minutes = stats['avg_time'] // 60
        seconds = stats['avg_time'] % 60
        best_min = stats['best_time'] // 60
        best_sec = stats['best_time'] % 60
        
        msg = (f"📊 Estatísticas:\n"
               f"Total: {stats['total_games']} jogos\n"
               f"Completos: {stats['completed_games']}\n"
               f"Tempo médio: {minutes}:{seconds:02d}\n"
               f"Melhor tempo: {best_min}:{best_sec:02d}\n"
               f"Dicas usadas: {stats['total_hints']}")
        
        self.status_label.text = msg
        
        print("\nÚltimos jogos:")
        for game in history[-3:]:
            status = "✅" if game.get('completed') else "⏳"
            print(f"{status} {game['date']} - {game['difficulty']} - {game['time_spent']}s")
    
    def on_complete(self):
        """Chamado quando o jogador completa o puzzle"""
        self.data_manager.add_to_history(
            puzzle_id=str(self.current_puzzle)[:10],
            difficulty=self.difficulty,
            time_spent=self.elapsed_time,
            hints_used=self.hints_used,
            completed=True
        )
        self.data_manager.delete_saved_game()