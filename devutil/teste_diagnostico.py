# teste_diagnostico.py
from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.label import MDLabel
from kivy.core.window import Window

Window.size = (400, 500)

class GameScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        print("GameScreen.__init__ chamado")
        self.layout = None  # ← INICIALIZA!
    
    def on_pre_enter(self, *args):
        print("GameScreen.on_pre_enter chamado")
        self.build_ui()
    
    def build_ui(self):
        print("build_ui iniciando...")
        
        # VERIFICA se já tem layout
        if self.layout is None:
            print("Criando novo layout...")
            self.layout = BoxLayout(orientation='vertical', padding=20)
        else:
            print("Layout já existe, limpando...")
            self.layout.clear_widgets()
        
        # Adiciona conteúdo
        self.layout.add_widget(MDLabel(
            text="Tela do Jogo",
            halign='center',
            font_style='H4'
        ))
        
        btn = MDRaisedButton(text="Botão Teste")
        self.layout.add_widget(btn)
        
        # Só adiciona à tela se não estiver já
        if self.layout not in self.children:
            self.add_widget(self.layout)
        
        print("✅ build_ui concluído")

class TestApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Light"
        
        sm = ScreenManager()
        sm.add_widget(GameScreen(name='game'))
        
        return sm

if __name__ == '__main__':
    print("=" * 50)
    print("TESTE DE DIAGNÓSTICO")
    print("=" * 50)
    TestApp().run()
    