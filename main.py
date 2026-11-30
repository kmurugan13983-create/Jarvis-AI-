import os
import json
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

STATE_FILE = "jarvis_power_state.json"

class MainJarvisApp(App):
    def build(self):
        self.icon = "icon_512.png"
        self.is_on = self.load_state()

        layout = BoxLayout(orientation="vertical", padding=40, spacing=25)
        self.status_label = Label(
            text="STATUS: ON" if self.is_on else "STATUS: OFF",
            font_size="28sp"
        )
        self.toggle_btn = Button(
            text="TURN OFF" if self.is_on else "TURN ON",
            font_size="26sp",
            size_hint=(1, 0.35)
        )
        self.toggle_btn.bind(on_press=self.toggle_power)

        layout.add_widget(self.status_label)
        layout.add_widget(self.toggle_btn)
        return layout

    def load_state(self) -> bool:
        if os.path.exists(STATE_FILE):
            with open(STATE_FILE, "r", encoding="utf-8") as f:
                return bool(json.load(f).get("active", False))
        return False

    def save_state(self, active: bool) -> None:
        with open(STATE_FILE, "w", encoding="utf-8") as f:
            json.dump({"active": active}, f)

    def toggle_power(self, instance) -> None:
        self.is_on = not self.is_on
        self.save_state(self.is_on)
        if self.is_on:
            self.status_label.text = "STATUS: ON"
            self.toggle_btn.text = "TURN OFF"
        else:
            self.status_label.text = "STATUS: OFF"
            self.toggle_btn.text = "TURN ON"

if __name__ == "__main__":
    MainJarvisApp().run()
