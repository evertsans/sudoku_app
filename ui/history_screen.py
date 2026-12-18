# ui/history_screen.py
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivymd.uix.label import MDLabel
from kivymd.uix.card import MDCard
from sudoku.data_manager import DataManager

class HistoryScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.data_manager = DataManager()
        self.build_ui()
    
    def on_pre_enter(self):
        self.refresh_history()
    
    def build_ui(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        
        # Título
        title = MDLabel(
            text='📊 Histórico de Jogos',
            halign='center',
            font_style='H4'
        )
        layout.add_widget(title)
        
        # ScrollView para lista
        scroll = ScrollView()
        self.history_list = BoxLayout(orientation='vertical', size_hint_y=None, spacing=5)
        self.history_list.bind(minimum_height=self.history_list.setter('height'))
        scroll.add_widget(self.history_list)
        layout.add_widget(scroll)
        
        # Botão voltar
        from kivymd.uix.button import MDRaisedButton
        btn_back = MDRaisedButton(
            text='Voltar ao Menu',
            size_hint=(0.5, 0.1),
            pos_hint={'center_x': 0.5},
            on_press=self.go_back
        )
        layout.add_widget(btn_back)
        
        self.add_widget(layout)
    
    def refresh_history(self):
        """Atualiza lista de histórico"""
        self.history_list.clear_widgets()
        history = self.data_manager.load_history()
        stats = self.data_manager.get_game_stats()
        
        # Estatísticas
        stats_card = MDCard(
            orientation='vertical',
            padding=10,
            size_hint_y=None,
            height=120
        )
        
        stats_card.add_widget(MDLabel(
            text=f"Total: {stats['total_games']} jogos",
            halign='left'
        ))
        stats_card.add_widget(MDLabel(
            text=f"Completos: {stats['completed_games']}",
            halign='left'
        ))
        stats_card.add_widget(MDLabel(
            text=f"Melhor tempo: {stats['best_time'] // 60}:{stats['best_time'] % 60:02d}",
            halign='left'
        ))
        
        self.history_list.add_widget(stats_card)
        
        # Lista de jogos
        for game in reversed(history[-20:]):  # Últimos 20
            card = MDCard(
                orientation='horizontal',
                padding=10,
                size_hint_y=None,
                height=60
            )
            
            status = "✅" if game.get('completed') else "⏳"
            time_str = f"{game['time_spent'] // 60}:{game['time_spent'] % 60:02d}"
            
            card.add_widget(MDLabel(
                text=f"{status} {game['date'][:10]}",
                halign='left',
                size_hint_x=0.4
            ))
            card.add_widget(MDLabel(
                text=f"{game['difficulty']}",
                halign='center',
                size_hint_x=0.2
            ))
            card.add_widget(MDLabel(
                text=f"{time_str}",
                halign='right',
                size_hint_x=0.2
            ))
            
            self.history_list.add_widget(card)
    
    def go_back(self, instance):
        self.manager.current = 'menu'