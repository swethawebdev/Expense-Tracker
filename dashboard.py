
import tkinter as tk
from database import get_total_income, get_total_expense


class Dashboard:

    def __init__(self, parent):
        self.parent = parent
        self.create_dashboard()

    def create_dashboard(self):

        tk.Label(
            self.parent,
            text="Dashboard",
            font=("Arial", 24, "bold"),
            bg="#F4F6FA",
            fg="#172554"
        ).pack(anchor="w", padx=30, pady=25)

        income = get_total_income()
        expense = get_total_expense()
        balance = income - expense

        cards_frame = tk.Frame(
            self.parent,
            bg="#F4F6FA"
        )
        cards_frame.pack(fill="x", padx=20)

        self.create_card(
            cards_frame,
            "Total Income",
            income,
            "#DCFCE7",
            "#166534"
        )

        self.create_card(
            cards_frame,
            "Total Expense",
            expense,
            "#FEE2E2",
            "#991B1B"
        )

        self.create_card(
            cards_frame,
            "Available Balance",
            balance,
            "#DBEAFE",
            "#1E40AF"
        )

    def create_card(self, parent, title, amount, bg_color, text_color):

        card = tk.Frame(
            parent,
            bg=bg_color,
            width=220,
            height=140
        )
        card.pack(side="left", padx=10, pady=20)
        card.pack_propagate(False)

        tk.Label(
            card,
            text=title,
            font=("Arial", 13, "bold"),
            bg=bg_color,
            fg=text_color
        ).pack(pady=15)

        tk.Label(
            card,
            text=f"₹ {amount:.2f}",
            font=("Arial", 20, "bold"),
            bg=bg_color,
            fg=text_color
        ).pack()
