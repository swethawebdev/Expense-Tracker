
import tkinter as tk
from dashboard import Dashboard
from add_transaction import AddTransaction
from transaction_history import TransactionHistory
from reports import Reports


class ExpenseTracker:

    def __init__(self, root):
        self.root = root
        self.root.title("Expense Tracker Dashboard")
        self.root.geometry("1100x650")
        self.root.configure(bg="#F4F6FA")

        self.create_sidebar()
        self.create_main_area()

        self.show_dashboard()

    def create_sidebar(self):
        self.sidebar = tk.Frame(
            self.root,
            bg="#172554",
            width=220
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="Expense Tracker",
            bg="#172554",
            fg="white",
            font=("Arial", 18, "bold")
        ).pack(pady=30)

        buttons = [
            ("Dashboard", self.show_dashboard),
            ("Add Transaction", self.show_add_transaction),
            ("Transaction History", self.show_history),
            ("Reports", self.show_reports)
        ]

        for text, command in buttons:
            tk.Button(
                self.sidebar,
                text=text,
                command=command,
                bg="#1E40AF",
                fg="white",
                font=("Arial", 11, "bold"),
                width=20,
                pady=10,
                relief="flat"
            ).pack(pady=8)

    def create_main_area(self):
        self.main_area = tk.Frame(
            self.root,
            bg="#F4F6FA"
        )
        self.main_area.pack(
            side="right",
            fill="both",
            expand=True
        )

    def clear_main_area(self):
        for widget in self.main_area.winfo_children():
            widget.destroy()

    def show_dashboard(self):
        self.clear_main_area()
        Dashboard(self.main_area)

    def show_add_transaction(self):
        self.clear_main_area()
        AddTransaction(self.main_area)

    def show_history(self):
        self.clear_main_area()
        TransactionHistory(self.main_area)

    def show_reports(self):
        self.clear_main_area()
        Reports(self.main_area)


if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTracker(root)
    root.mainloop()
