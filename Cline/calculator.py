"""
Simple Calculator App using Tkinter GUI
"""

import tkinter as tk
from tkinter import messagebox


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#2c3e50")

        self.expression = ""
        self.result_var = tk.StringVar()
        self.result_var.set("0")

        self.create_widgets()

    def create_widgets(self):
        # Display frame
        display_frame = tk.Frame(self.root, bg="#34495e", height=100)
        display_frame.pack(fill=tk.BOTH, padx=10, pady=10)

        # Result display
        display = tk.Entry(
            display_frame,
            textvariable=self.result_var,
            font=("Arial", 24, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1",
            bd=0,
            justify=tk.RIGHT,
            state="readonly"
        )
        display.pack(fill=tk.BOTH, ipady=20, padx=10, pady=10)

        # Buttons frame
        buttons_frame = tk.Frame(self.root, bg="#2c3e50")
        buttons_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Button configuration
        buttons = [
            ("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("/", 0, 3),
            ("4", 1, 0), ("5", 1, 1), ("6", 1, 2), ("*", 1, 3),
            ("1", 2, 0), ("2", 2, 1), ("3", 2, 2), ("-", 2, 3),
            ("C", 3, 0), ("0", 3, 1), (".", 3, 2), ("+", 3, 3),
            ("=", 4, 0, 4)  # Equal button spans all columns
        ]

        # Configure grid weights
        for i in range(5):
            buttons_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            buttons_frame.grid_columnconfigure(i, weight=1)

        # Create buttons
        for button_info in buttons:
            if len(button_info) == 4:
                text, row, col, colspan = button_info
                btn = tk.Button(
                    buttons_frame,
                    text=text,
                    font=("Arial", 18, "bold"),
                    bg="#3498db",
                    fg="white",
                    bd=0,
                    cursor="hand2",
                    command=lambda t=text: self.on_button_click(t)
                )
                btn.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=2, pady=2)
            else:
                text, row, col = button_info
                # Different colors for different button types
                if text in "0123456789.":
                    bg_color = "#ecf0f1"
                    fg_color = "#2c3e50"
                elif text == "C":
                    bg_color = "#e74c3c"
                    fg_color = "white"
                else:
                    bg_color = "#f39c12"
                    fg_color = "white"

                btn = tk.Button(
                    buttons_frame,
                    text=text,
                    font=("Arial", 18, "bold"),
                    bg=bg_color,
                    fg=fg_color,
                    bd=0,
                    cursor="hand2",
                    command=lambda t=text: self.on_button_click(t)
                )
                btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

            # Hover effects
            btn.bind("<Enter>", lambda e, b=btn: b.configure(bg="#2980b9" if b.cget("bg") == "#3498db" else "#bdc3c7" if b.cget("bg") == "#ecf0f1" else "#c0392b" if b.cget("bg") == "#e74c3c" else "#d68910" if b.cget("bg") == "#f39c12" else b.cget("bg")))
            btn.bind("<Leave>", lambda e, b=btn: b.configure(bg="#3498db" if b.cget("bg") == "#2980b9" else "#ecf0f1" if b.cget("bg") == "#bdc3c7" else "#e74c3c" if b.cget("bg") == "#c0392b" else "#f39c12" if b.cget("bg") == "#d68910" else b.cget("bg")))

    def on_button_click(self, char):
        if char == "C":
            self.expression = ""
            self.result_var.set("0")
        elif char == "=":
            try:
                # Replace visual operators with Python operators
                eval_expression = self.expression.replace("×", "*").replace("÷", "/")
                result = str(eval(eval_expression))
                self.result_var.set(result)
                self.expression = result
            except ZeroDivisionError:
                messagebox.showerror("Error", "Cannot divide by zero!")
                self.expression = ""
                self.result_var.set("0")
            except SyntaxError:
                messagebox.showerror("Error", "Invalid expression!")
                self.expression = ""
                self.result_var.set("0")
        elif char == ".":
            # Prevent multiple decimal points in current number
            if "." not in self.expression.split("/")[-1].split("*")[-1].split("+")[-1].split("-")[-1]:
                self.expression += char
                self.result_var.set(self.expression)
        else:
            self.expression += str(char)
            self.result_var.set(self.expression)


def main():
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()