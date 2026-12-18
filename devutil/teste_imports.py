# teste_imports.py
print("Testando imports individuais...")
print("=" * 50)

try:
    print("1. Importando sudoku.generator...")
    from sudoku.generator import SudokuGenerator
    print("   ✅ OK")
except Exception as e:
    print(f"   ❌ Falhou: {e}")

print("-" * 30)

try:
    print("2. Importando ui.menu_screen...")
    from ui.menu_screen import MenuScreen
    print("   ✅ OK")
except Exception as e:
    print(f"   ❌ Falhou: {e}")

print("-" * 30)

try:
    print("3. Importando ui.game_screen...")
    from ui.game_screen_00 import GameScreen
    print("   ✅ OK")
except Exception as e:
    print(f"   ❌ Falhou: {e}")

print("=" * 50)