# sudoku/difficulty.py
DIFFICULTY_LEVELS = {
    'easy': {
        'name': 'Fácil',
        'removals': (35, 40),
        'color': (0, 200, 0),  # Verde
        'description': 'Perfeito para iniciantes'
    },
    'medium': {
        'name': 'Médio',
        'removals': (45, 50),
        'color': (255, 165, 0),  # Laranja
        'description': 'Desafio balanceado'
    },
    'hard': {
        'name': 'Difícil',
        'removals': (50, 55),
        'color': (255, 0, 0),  # Vermelho
        'description': 'Para jogadores experientes'
    },
    'expert': {
        'name': 'Expert',
        'removals': (55, 60),
        'color': (128, 0, 128),  # Roxo
        'description': 'Extremamente desafiador'
    }
}

def get_difficulty_stats(difficulty: str) -> dict:
    """Retorna estatísticas de uma dificuldade"""
    return DIFFICULTY_LEVELS.get(difficulty, DIFFICULTY_LEVELS['medium'])