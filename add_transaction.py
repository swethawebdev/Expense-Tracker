
import tkinter as tk
from tkinter import messagebox
from database import insert_transaction


class AddTransaction:

    def __init__(self, parent):
        self.parent = parent
        self.create_form()

    def create_form(self):

        tk.Label(
            self.parent,
            text="Add Transaction",
            font=("Arial", 24, "bold"),
            bg="#F4F6FA",
            fg="#172554"
        ).pack(anchor="w", padx=30, pady=25)

        form = tk.Frame(self.parent, bg="white", padx=30, pady=25)
        form.pack(anchor="nw", padx=30, pady=10)

        self.title_entry = self.create_field(form, "Title")
        self.amount_entry = self.create_field(form, "Amount")

        tk.Label(
            form,
            text="Type",
            bg="white",
            font=("Arial", 11, "bold")
        ).pack(anchor="w", pady=5)

        self.type_var = tk.StringVar(value="Expense")

        tk.OptionMenu(
            form,
            self.type_var,
            "Income",
            "Expense"
        ).pack(anchor="w", pady=5)

        self.category_entry = self.create_field(form, "Category")
        self.date_entry = self.create_field(form, "Date (YYYY-MM-DD)")

        tk.Button(
            form,
            text="Save Transaction",
            command=self.save_transaction,
            bg="#1E40AF",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=10
        ).pack(pady=20)

    def create_field(self, parent, label):

        tk.Label(
            parent,
            text=label,
            bg="white",
            font=("Arial", 11, "bold")
        ).pack(anchor="w", pady=5)

        entry = tk.Entry(parent, width=35, font=("Arial", 11))
        entry.pack(anchor="w", pady=5)

        return entry

    def save_transaction(self):

        title = self.title_entry.get().strip()
        amount = self.amount_entry.get().strip()
        transaction_type = self.type_var.get()
        category = self.category_entry.get().strip()
        date = self.date_entry.get().strip()

        if not title or not amount or not date:
            messagebox.showerror("Error", "Please fill all required fields")
            return

        try:
            amount = float(amount)

            if amount <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror("Error", "Enter a valid positive amount")
            return

        insert_transaction(
            title,
            amount,
            transaction_type,
            category,
            date
        )

        messagebox.showinfo("Success", "Transaction added successfully!")

        self.title_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)
        self.category_entry.delete(0, tk.END)
        self.date_entry.delete(0, tk.END)
