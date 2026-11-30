from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.switch import Switch
from kivy.uix.label import Label

class JarvisSwitchApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=40, spacing=20)
        self.status = Label(text="OFF", font_size="32sp")
        toggle = Switch(active=False)
        toggle.bind(active=self.on_toggle)
        layout.add_widget(self.status)
        layout.add_widget(toggle)
        return layout

    def on_toggle(self, instance, value):
        self.status.text = "ON" if value else "OFF"

if __name__ == "__main__":
    JarvisSwitchApp().run()
