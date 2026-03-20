import tkinter as tk
from tkinter import messagebox

class Calculator:
    def __init__(self, start_value=0.0):
        self.current = start_value
        self.history = [start_value]

    def add(self, n):
        self.current += n
        self.history.append(self.current)
        return self

    def subtract(self, n):
        self.current -= n
        self.history.append(self.current)
        return self

    def multiply(self, n):
        self.current *= n
        self.history.append(self.current)
        return self

    def divide(self, n):
        if n == 0:
            return "Error"
        self.current /= n
        self.history.append(self.current)
        return self

    def clear(self):
        self.current = 0.0
        self.history = [0.0]
        return self

class CalculatorApp:
    def __init__(self, root):
        self.calc = Calculator()
        self.root = root
        self.root.title("OOP Calculator")
        self.root.configure(bg="#1a1a1a")
        
        self.bg_color = "#1a1a1a"
        self.btn_color = "#2d2d2d"
        self.text_color = "#b0b0b0"
        self.accent_color = "#3d4451"

        self.entry = tk.Entry(
            root, font=("Helvetica", 24), bg=self.bg_color, 
            fg=self.text_color, borderwidth=0, justify='right'
        )
        self.entry.grid(row=0, column=0, columnspan=4, padx=20, pady=20)

        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', 'x',
            '1', '2', '3', '-',
            'C', '0', '=', '+'
        ]

        row = 1
        col = 0
        for btn in buttons:
            color = self.accent_color if not btn.isdigit() and btn != 'C' else self.btn_color
            tk.Button(
                root, text=btn, width=5, height=2, font=("Helvetica", 14),
                bg=color, fg=self.text_color, activebackground="#4a4a4a",
                command=lambda b=btn: self.on_click(b), borderwidth=0
            ).grid(row=row, column=col, padx=5, pady=5)
            col += 1
            if col > 3:
                col = 0
                row += 1

    def on_click(self, btn):
        try:
            current_val = self.entry.get()
            if btn == "=":
                expression = current_val.replace('x', '*')
                result = eval(expression)
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
            elif btn == "C":
                self.entry.delete(0, tk.END)
                self.calc.clear()
            else:
                self.entry.insert(tk.END, btn)
        except Exception:
            messagebox.showerror("Error", "Invalid Input")

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()