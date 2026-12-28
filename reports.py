
import tkinter as tk
from tkinter import ttk

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from database import (
    get_total_income,
    get_total_expense,
    get_transactions,
    get_monthly_expenses
)


class Reports:

    def __init__(self, parent):
        self.parent = parent
        self.create_reports()

    def create_reports(self):

        tk.Label(
            self.parent,
            text="Expense Reports",
            font=("Arial", 24, "bold"),
            bg="#F4F6FA",
            fg="#172554"
        ).pack(anchor="w", padx=30, pady=25)

        income = get_total_income()
        expense = get_total_expense()
        balance = income - expense

        summary = tk.Frame(self.parent, bg="#F4F6FA")
        summary.pack(fill="x", padx=30)

        self.create_summary(summary, "Income", income)
        self.create_summary(summary, "Expense", expense)
        self.create_summary(summary, "Balance", balance)

        tk.Label(
            self.parent,
            text="Category-wise Expense",
            font=("Arial", 16, "bold"),
            bg="#F4F6FA",
            fg="#172554"
        ).pack(anchor="w", padx=30, pady=20)

        columns = ("Category", "Total Expense")

        self.tree = ttk.Treeview(
            self.parent,
            columns=columns,
            show="headings",
            height=8
        )

        self.tree.heading("Category", text="Category")
        self.tree.heading("Total Expense", text="Total Expense")

        self.tree.column("Category", width=200)
        self.tree.column("Total Expense", width=200)

        self.tree.pack(fill="x", padx=30, pady=10)

        self.load_category_report()

        # Monthly Expense Chart
        self.create_monthly_chart()

    def create_summary(self, parent, title, amount):

        card = tk.Frame(
            parent,
            bg="white",
            width=200,
            height=100
        )

        card.pack(side="left", padx=10, pady=10)
        card.pack_propagate(False)

        tk.Label(
            card,
            text=title,
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#172554"
        ).pack(pady=10)

        tk.Label(
            card,
            text=f"₹ {amount:.2f}",
            font=("Arial", 17, "bold"),
            bg="white",
            fg="#1E40AF"
        ).pack()

    def load_category_report(self):

        transactions = get_transactions()
        category_totals = {}

        for transaction in transactions:

            transaction_type = transaction[3]
            category = transaction[4]
            amount = transaction[2]

            if transaction_type == "Expense":

                if category in category_totals:
                    category_totals[category] += amount
                else:
                    category_totals[category] = amount

        for category, total in category_totals.items():

            self.tree.insert(
                "",
                "end",
                values=(category, f"₹ {total:.2f}")
            )

    def create_monthly_chart(self):

        data = get_monthly_expenses()

        if not data:
            tk.Label(
                self.parent,
                text="No expense data available",
                bg="#F4F6FA"
            ).pack(pady=20)
            return

        months = [row[0] for row in data]
        amounts = [row[1] for row in data]

        figure, ax = plt.subplots(figsize=(7, 3))

        ax.bar(months, amounts)

        ax.set_title("Monthly Expense Report")
        ax.set_xlabel("Month")
        ax.set_ylabel("Amount (₹)")

        figure.tight_layout()

        canvas = FigureCanvasTkAgg(
            figure,
            master=self.parent
        )

        canvas.draw()
        canvas.get_tk_widget().pack(pady=20)
