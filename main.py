import subprocess
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

class JarvisSwitchScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=50, spacing=30, **kwargs)
        self.is_on = False
        self.status_label = Label(text="JARVIS AI: OFF", font_size="34sp")
        self.switch_btn = Button(text="ON", font_size="32sp", size_hint=(1, 0.35))
        self.switch_btn.bind(on_press=self.toggle_state)
        self.add_widget(self.status_label)
        self.add_widget(self.switch_btn)

    def toggle_state(self, instance):
        self.is_on = not self.is_on
        if self.is_on:
            self.status_label.text = "JARVIS AI: ON"
            self.switch_btn.text = "OFF"
            try:
                subprocess.Popen(["am", "start", "-n", "com.termux/.HomeActivity"])
            except Exception:
                pass
        else:
            self.status_label.text = "JARVIS AI: OFF"
            self.switch_btn.text = "ON"

class JarvisAIApp(App):
    def build(self):
        self.title = "ஜார்விஸ் ஏஐ"
        return JarvisSwitchScreen()

if __name__ == "__main__":
    JarvisAIApp().run()
