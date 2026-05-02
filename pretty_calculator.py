import tkinter as tk
from tkinter import ttk


class PrettyCalculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Out-of-this-World Calculator")
        self.configure(bg="#1b1f3b")
        self.geometry("360x520")
        self.resizable(False, False)

        self.style = ttk.Style(self)
        self.style.theme_use("clam")
        self.style.configure("TButton",
                             font=("Segoe UI", 14, "bold"),
                             foreground="#ffffff",
                             background="#444d8a",
                             borderwidth=0,
                             focusthickness=3,
                             focuscolor="#ff7f50")
        self.style.map("TButton",
                       background=[("active", "#5b6bc6")],
                       relief=[("pressed", "sunken")])

        self.expression = ""
        self._create_widgets()

    def _create_widgets(self):
        top_frame = tk.Frame(self, bg="#1b1f3b")
        top_frame.pack(expand=True, fill="both", padx=16, pady=(16, 8))

        self.display = tk.Label(top_frame,
                                text="0",
                                anchor="e",
                                font=("Segoe UI", 36, "bold"),
                                bg="#262b57",
                                fg="#ffffff",
                                padx=10,
                                pady=20,
                                wraplength=320)
        self.display.pack(fill="both", expand=True, pady=(0, 10))

        subtext = tk.Label(top_frame,
                           text="Tap the buttons below to calculate with cosmic style",
                           anchor="w",
                           font=("Segoe UI", 10),
                           bg="#1b1f3b",
                           fg="#d3d6f0")
        subtext.pack(fill="x")

        button_frame = tk.Frame(self, bg="#1b1f3b")
        button_frame.pack(expand=True, fill="both", padx=16, pady=(8, 16))

        buttons = [
            ["C", "⌫", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "=", "()"]
        ]

        for row_index, row in enumerate(buttons):
            button_frame.rowconfigure(row_index, weight=1)
            for col_index, label in enumerate(row):
                button_frame.columnconfigure(col_index, weight=1)
                btn = ttk.Button(button_frame,
                                 text=label,
                                 command=lambda value=label: self.on_button(value))
                btn.grid(row=row_index, column=col_index, sticky="nsew", padx=6, pady=6)
                if label == "=":
                    btn.configure(style="Accent.TButton")

        self.style.configure("Accent.TButton",
                             background="#ff8e3c",
                             foreground="#1b1f1f",
                             font=("Segoe UI", 16, "bold"))
        self.style.map("Accent.TButton",
                       background=[("active", "#ffb56f")])

    def on_button(self, value: str) -> None:
        if value == "C":
            self.expression = ""
            self._update_display("0")
        elif value == "⌫":
            self.expression = self.expression[:-1]
            self._update_display(self.expression or "0")
        elif value == "=":
            self._calculate_result()
        elif value == "()":
            self._insert_parentheses()
        else:
            self._append_value(value)

    def _append_value(self, value: str) -> None:
        if self.expression == "" and value in "+-*/%":
            return
        self.expression += value
        self._update_display(self.expression)

    def _insert_parentheses(self) -> None:
        if self.expression.count("(") == self.expression.count(")"):
            self.expression += "("
        else:
            self.expression += ")"
        self._update_display(self.expression)

    def _calculate_result(self) -> None:
        if not self.expression:
            return
        try:
            safe_expression = self.expression.replace("%", "/100")
            result = eval(safe_expression, {}, {})
            self.expression = str(result)
            self._update_display(self.expression)
        except Exception:
            self.expression = ""
            self._update_display("Error")

    def _update_display(self, text: str) -> None:
        if len(text) > 15:
            text = text[:15]
        self.display.configure(text=text)


if __name__ == "__main__":
    app = PrettyCalculator()
    app.mainloop()
