# Teste do gerador
if __name__ == "__main__":
    generator = SudokuGenerator()
    
    print("Testando gerador de Sudoku...")
    print("-" * 30)
    
    for diff in ['easy', 'medium', 'hard', 'expert']:
        puzzle, solution = generator.generate(diff)
        
        # Conta células vazias
        empty_cells = sum(1 for row in puzzle for cell in row if cell == 0)
        
        print(f"\nDificuldade: {diff.upper()}")
        print(f"Células vazias: {empty_cells}")
        print(f"Densidade: {(81-empty_cells)/81*100:.1f}%")
        
        # Mostra exemplo
        print("\nExemplo (primeiras linhas):")
        for i in range(3):
            row = " ".join(str(x) if x != 0 else "." for x in puzzle[i])
            print(row)