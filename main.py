import subprocess
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

class JarvisControlPanel(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=50, spacing=30, **kwargs)
        self.state_on = False
        self.lbl = Label(text="JARVIS: OFF", font_size="34sp")
        self.btn = Button(text="ON", font_size="30sp", size_hint=(1, 0.35))
        self.btn.bind(on_press=self.toggle_jarvis)
        self.add_widget(self.lbl)
        self.add_widget(self.btn)

    def toggle_jarvis(self, instance):
        self.state_on = not self.state_on
        if self.state_on:
            self.lbl.text = "JARVIS: ON"
            self.btn.text = "OFF"
            try:
                subprocess.Popen(["am", "start", "-n", "com.termux/.HomeActivity"])
            except Exception:
                pass
        else:
            self.lbl.text = "JARVIS: OFF"
            self.btn.text = "ON"

class JarvisMainApp(App):
    def build(self):
        self.title = "JARVIS"
        return JarvisControlPanel()

if __name__ == "__main__":
    JarvisMainApp().run()
