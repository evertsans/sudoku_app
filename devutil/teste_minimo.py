# teste_minimo.py
from kivymd.app import MDApp
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.label import MDLabel
from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window

# Define tamanho da janela para desenvolvimento
Window.size = (350, 600)

class TestApp(MDApp):
    def build(self):
        # Configurações do tema KivyMD
        self.theme_cls.theme_style = "Light"  # Pode ser "Light" ou "Dark"
        self.theme_cls.primary_palette = "Blue"  # Cores: Blue, Red, Green, Purple, etc.
        self.theme_cls.accent_palette = "Orange"
        
        # Layout principal
        layout = BoxLayout(orientation='vertical', padding=40, spacing=30)
        
        # Título
        title = MDLabel(
            text="🚀 Teste KivyMD",
            halign="center",
            font_style="H4",
            theme_text_color="Primary"
        )
        
        # Subtítulo
        subtitle = MDLabel(
            text="Se esta janela aparecer,\nseu KivyMD está funcionando!",
            halign="center",
            font_style="H6",
            theme_text_color="Secondary"
        )
        
        # Botão de teste
        button = MDRaisedButton(
            text="Clique para testar",
            size_hint=(0.8, 0.15),
            pos_hint={"center_x": 0.5},
            on_release=self.on_button_click
        )
        
        # Status
        self.status_label = MDLabel(
            text="Status: Aguardando clique...",
            halign="center",
            theme_text_color="Hint"
        )
        
        # Adiciona widgets ao layout
        layout.add_widget(title)
        layout.add_widget(subtitle)
        layout.add_widget(button)
        layout.add_widget(self.status_label)
        
        return layout
    
    def on_button_click(self, instance):
        """Função chamada quando o botão é clicado"""
        self.status_label.text = "Status: ✅ Funcionando perfeitamente!"
        print("✅ Botão clicado! KivyMD está funcionando.")
    
    def on_start(self):
        """Executado quando o app inicia"""
        print("=" * 50)
        print("Teste KivyMD iniciado!")
        print("Versão Python:", __import__('sys').version)
        print("=" * 50)

if __name__ == '__main__':
    print("Iniciando teste do KivyMD...")
    TestApp().run()