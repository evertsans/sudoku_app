# sudoku/data_manager.py
import json
import os
from datetime import datetime
import random

class DataManager:
    """Gerencia salvamento e histórico de jogos"""
    
    def __init__(self):
        # Cria pasta data se não existir
        self.data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
        
        self.saved_game_file = os.path.join(self.data_dir, 'saved_game.json')
        self.history_file = os.path.join(self.data_dir, 'history.json')
    
    def save_game(self, puzzle, solution, user_state, difficulty, elapsed_time):
        """Salva o jogo atual"""
        game_data = {
            'puzzle': puzzle,
            'solution': solution,
            'user_state': user_state,
            'difficulty': difficulty,
            'elapsed_time': elapsed_time,
            'saved_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        try:
            with open(self.saved_game_file, 'w', encoding='utf-8') as f:
                json.dump(game_data, f)
            return True
        except Exception as e:
            print(f"Erro ao salvar jogo: {e}")
            return False
    
    def load_saved_game(self):
        """Carrega o jogo salvo"""
        try:
            if os.path.exists(self.saved_game_file):
                with open(self.saved_game_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Erro ao carregar jogo: {e}")
        return None
    
    def add_to_history(self, puzzle_id, difficulty, time_spent, hints_used, completed):
        """Adiciona um jogo ao histórico"""
        history = self.load_history()
        
        # Gera ID único para o jogo
        game_id = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{random.randint(1000, 9999)}"
        
        game_entry = {
            'id': game_id,
            'puzzle_id': puzzle_id,  # Hash do puzzle para identificar jogos repetidos
            'difficulty': difficulty,
            'time_spent': time_spent,
            'hints_used': hints_used,
            'completed': completed,
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        history.append(game_entry)
        
        # Mantém apenas os últimos 50 jogos
        if len(history) > 50:
            history = history[-50:]
        
        try:
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(history, f, indent=2)
            return True
        except Exception as e:
            print(f"Erro ao salvar histórico: {e}")
            return False
    
    def load_history(self):
        """Carrega o histórico de jogos"""
        try:
            if os.path.exists(self.history_file):
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Erro ao carregar histórico: {e}")
        return []
    
    def get_game_stats(self):
        """Retorna estatísticas dos jogos"""
        history = self.load_history()
        
        if not history:
            return {
                'total_games': 0,
                'completed_games': 0,
                'avg_time': 0,
                'best_time': 0,
                'total_hints': 0
            }
        
        completed = [g for g in history if g.get('completed', False)]
        
        stats = {
            'total_games': len(history),
            'completed_games': len(completed),
            'avg_time': sum(g.get('time_spent', 0) for g in completed) // max(len(completed), 1),
            'best_time': min((g.get('time_spent', 999999) for g in completed), default=0),
            'total_hints': sum(g.get('hints_used', 0) for g in history)
        }
        
        return stats
    
    def delete_saved_game(self):
        """Remove o jogo salvo"""
        try:
            if os.path.exists(self.saved_game_file):
                os.remove(self.saved_game_file)
                return True
        except Exception as e:
            print(f"Erro ao deletar jogo salvo: {e}")
        return False