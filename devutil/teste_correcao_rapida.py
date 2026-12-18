# teste_correcao_rapida.py
print("Testando gerador de Sudoku...")

from sudoku.generator import SudokuGenerator

# Testa o gerador
generator = SudokuGenerator()

print("\nTestando geração de puzzles:")
for difficulty in ['easy', 'medium', 'hard', 'expert']:
    try:
        puzzle, solution = generator.generate(difficulty)
        empty_cells = puzzle.count(0)
        print(f"✅ {difficulty}: {empty_cells} células vazias")
        
        # Mostra primeiras 9 células como exemplo
        sample = puzzle[:9]
        print(f"   Amostra: {sample}")
        
    except Exception as e:
        print(f"❌ {difficulty}: ERRO - {e}")

print("\n" + "="*50)
print("Se apareceram os ✅, o gerador está funcionando!")
print("="*50)