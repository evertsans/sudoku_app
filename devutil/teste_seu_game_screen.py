# teste_seu_game_screen.py
import sys
import os

# Adiciona a pasta do projeto ao path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    print("Tentando importar seu GameScreen...")
    from ui.game_screen_00 import GameScreen
    print("✅ Import bem sucedido!")
    
    # Tenta instanciar
    print("\nTentando instanciar GameScreen...")
    screen = GameScreen()
    print("✅ Instanciação bem sucedida!")
    
    # Verifica métodos
    print("\nVerificando métodos existentes...")
    methods = [method for method in dir(screen) if not method.startswith('_')]
    print(f"Métodos disponíveis: {methods}")
    
    # Verifica métodos específicos
    required_methods = ['check_solution', 'give_hint', 'new_game']
    for method in required_methods:
        if hasattr(screen, method):
            print(f"✅ Método '{method}' existe")
        else:
            print(f"❌ Método '{method}' FALTA!")
    
except Exception as e:
    print(f"\n❌ ERRO: {e}")
    import traceback
    traceback.print_exc()