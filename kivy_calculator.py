from kivymd.app import MDApp
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.label import MDLabel
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.screen import MDScreen

class CalculatorApp(MDApp):
    def build(self):
        self.expression = ""

        self.screen = MDScreen()
        self.layout = MDBoxLayout(orientation="vertical", padding=20, spacing=10)

        self.display = MDLabel(
            text="0",
            halign="right",
            font_style="H4",
            theme_text_color="Custom",
            text_color=(0, 0, 0, 1),
            size_hint_y=None,
            height=100
        )
        self.layout.add_widget(self.display)

        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["C", "0", "=", "+"],
        ]

        for row in buttons:
            row_layout = MDBoxLayout(spacing=10)
            for label in row:
                btn = MDRaisedButton(
                    text=label,
                    size_hint=(1, 1),
                    font_size=24,
                    on_release=self.on_button_press
                )
                row_layout.add_widget(btn)
            self.layout.add_widget(row_layout)

        self.screen.add_widget(self.layout)
        return self.screen

    def on_button_press(self, instance):
        text = instance.text

        if text == "C":
            self.expression = ""
            self.display.text = "0"
        elif text == "=":
            try:
                result = str(eval(self.expression))
                self.display.text = result
                self.expression = result
            except Exception:
                self.display.text = "Error"
                self.expression = ""
        else:
            self.expression += text
            self.display.text = self.expression

if __name__ == "__main__":
    CalculatorApp().run()
