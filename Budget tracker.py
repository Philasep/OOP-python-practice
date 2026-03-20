import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class BudgetTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, category, amount):
        try:
            self.expenses.append({"category": category, "amount": float(amount)})
            return True
        except ValueError:
            return False

    def get_totals(self):
        totals = {}
        for e in self.expenses:
            cat = e["category"]
            totals[cat] = totals.get(cat, 0) + e["amount"]
        return totals

class BudgetApp:
    def __init__(self, root):
        self.tracker = BudgetTracker()
        self.root = root
        self.root.title("Budget Tracker")
        self.root.configure(bg="#1a1a1a")

        self.bg_color = "#1a1a1a"
        self.btn_color = "#2d2d2d"
        self.text_color = "#b0b0b0"
        self.accent_color = "#3d4451"

        frame = tk.Frame(root, bg=self.bg_color)
        frame.pack(padx=20, pady=20)

        tk.Label(frame, text="Category", bg=self.bg_color, fg=self.text_color).grid(row=0, column=0)
        self.cat_entry = tk.Entry(frame, bg=self.btn_color, fg=self.text_color, borderwidth=0)
        self.cat_entry.grid(row=0, column=1, padx=5)

        tk.Label(frame, text="Amount", bg=self.bg_color, fg=self.text_color).grid(row=1, column=0, pady=10)
        self.amt_entry = tk.Entry(frame, bg=self.btn_color, fg=self.text_color, borderwidth=0)
        self.amt_entry.grid(row=1, column=1, padx=5)

        tk.Button(frame, text="Add Expense", bg=self.accent_color, fg=self.text_color, 
                  borderwidth=0, command=self.add_and_update).grid(row=2, column=0, columnspan=2, sticky="we", pady=10)

        self.fig, self.ax = plt.subplots(figsize=(4, 4), facecolor=self.bg_color)
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.root)
        self.canvas.get_tk_widget().pack(padx=20, pady=20)
        self.update_chart()

    def add_and_update(self):
        cat = self.cat_entry.get()
        amt = self.amt_entry.get()
        if self.tracker.add_expense(cat, amt):
            self.cat_entry.delete(0, tk.END)
            self.amt_entry.delete(0, tk.END)
            self.update_chart()
        else:
            messagebox.showerror("Error", "Enter a valid amount")

    def update_chart(self):
        self.ax.clear()
        totals = self.tracker.get_totals()
        
        if not totals:
            self.ax.text(0.5, 0.5, "No Data", color=self.text_color, ha='center')
        else:
            labels = list(totals.keys())
            sizes = list(totals.values())
            colors = ['#3d4451', '#4c566a', '#2e3440', '#434c5e', '#3b4252']
            self.ax.pie(sizes, labels=labels, colors=colors, textprops={'color': self.text_color}, startangle=140)
            
        self.ax.set_facecolor(self.bg_color)
        self.canvas.draw()

if __name__ == "__main__":
    root = tk.Tk()
    app = BudgetApp(root)
    root.mainloop()