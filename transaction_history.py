
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

from database import get_transactions, update_transaction, delete_transaction


class TransactionHistory:

    def __init__(self, parent):
        self.parent = parent
        self.create_history()

    def create_history(self):

        tk.Label(
            self.parent,
            text="Transaction History",
            font=("Arial", 24, "bold"),
            bg="#F4F6FA",
            fg="#172554"
        ).pack(anchor="w", padx=30, pady=25)

        columns = ("ID", "Title", "Amount", "Type", "Category", "Date")

        self.tree = ttk.Treeview(
            self.parent,
            columns=columns,
            show="headings",
            height=15
        )

        for column in columns:
            self.tree.heading(column, text=column)
            self.tree.column(column, width=120)

        self.tree.pack(fill="both", expand=True, padx=30, pady=10)

        button_frame = tk.Frame(self.parent, bg="#F4F6FA")
        button_frame.pack(pady=15)

        tk.Button(
            button_frame,
            text="Edit Amount",
            command=self.edit_transaction,
            bg="#1E40AF",
            fg="white",
            padx=20,
            pady=8
        ).pack(side="left", padx=10)

        tk.Button(
            button_frame,
            text="Delete",
            command=self.remove_transaction,
            bg="#DC2626",
            fg="white",
            padx=20,
            pady=8
        ).pack(side="left", padx=10)

        self.load_transactions()

    def load_transactions(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        transactions = get_transactions()

        for transaction in transactions:
            self.tree.insert("", "end", values=transaction)

    def edit_transaction(self):

        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning("Warning", "Please select a transaction")
            return

        values = self.tree.item(selected[0], "values")
        transaction_id = values[0]

        new_amount = simpledialog.askfloat(
            "Edit Amount",
            "Enter new amount:",
            minvalue=0.01
        )

        if new_amount is None:
            return

        update_transaction(new_amount, transaction_id)

        messagebox.showinfo("Success", "Transaction updated successfully!")
        self.load_transactions()

    def remove_transaction(self):

        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning("Warning", "Please select a transaction")
            return

        values = self.tree.item(selected[0], "values")
        transaction_id = values[0]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this transaction?"
        )

        if confirm:
            delete_transaction(transaction_id)

            messagebox.showinfo("Success", "Transaction deleted successfully!")
            self.load_transactions()
