import os
import subprocess
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label

STATE_FILE = "/data/data/com.termux/files/home/.jarvis_switch_state"

class JarvisSwitchScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=40, spacing=25, **kwargs)
        self.is_on = self.load_state()

        if os.path.exists("mini_jarvis_logo.png"):
            self.logo = Image(source="mini_jarvis_logo.png", size_hint=(1, 0.35), allow_stretch=True)
            self.add_widget(self.logo)

        self.status_label = Label(
            text="JARVIS AI: ON" if self.is_on else "JARVIS AI: OFF",
            font_size="34sp",
            size_hint=(1, 0.25)
        )
        self.switch_btn = Button(
            text="OFF" if self.is_on else "ON",
            font_size="32sp",
            size_hint=(1, 0.35)
        )
        self.switch_btn.bind(on_press=self.toggle_state)
        self.add_widget(self.status_label)
        self.add_widget(self.switch_btn)

    def load_state(self):
        try:
            with open(STATE_FILE, "r") as f:
                return f.read().strip() == "ON"
        except Exception:
            return False

    def save_state(self, state_str):
        try:
            with open(STATE_FILE, "w") as f:
                f.write(state_str)
        except Exception:
            pass

    def toggle_state(self, instance):
        self.is_on = not self.is_on
        if self.is_on:
            self.save_state("ON")
            self.status_label.text = "JARVIS AI: ON"
            self.switch_btn.text = "OFF"
            try:
                subprocess.Popen(["am", "start", "-n", "com.termux/.HomeActivity"])
            except Exception:
                pass
        else:
            self.save_state("OFF")
            self.status_label.text = "JARVIS AI: OFF"
            self.switch_btn.text = "ON"
            try:
                subprocess.Popen([
                    "am", "broadcast", "-a", "com.termux.RUN_COMMAND",
                    "--es", "com.termux.RUN_COMMAND_PATH", "/data/data/com.termux/files/usr/bin/pkill",
                    "--esa", "com.termux.RUN_COMMAND_ARGUMENTS", "-f,jarvis.py"
                ])
            except Exception:
                pass

class JarvisAIApp(App):
    def build(self):
        self.title = "JARVIS AI"
        self.icon = "mini_jarvis_logo.png"
        return JarvisSwitchScreen()

if __name__ == "__main__":
    JarvisAIApp().run()
