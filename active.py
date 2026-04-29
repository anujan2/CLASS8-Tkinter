import tkinter as tk
from tkinter import messagebox
from tkinter import *

def calculate_bill():
    prices = {"Fries Meal": 2, "Lunch Meal": 2, "Burger Meal": 3, "Pizza Meal": 4, "Cheese Burger": 2.5, "Drinks": 1}
    quantities = {}

    for item in prices:
        try:
            qty = int(entries[item].get() or 0)
            if qty < 0:
                messagebox.showerror("Input Error", f"Quantity for {item} cannot be negative.")
                return
            quantities[item] = qty
        except ValueError:
            messagebox.showerror("Input Error", f"Invalid quantity entered for {item}.")
            return

    bill_details = "\n".join(f"{item}: {qty} x ${prices[item]} = ${qty * prices[item]:.2f}"
                              for item, qty in quantities.items() if qty > 0)
    total = sum(qty * prices[item] for item, qty in quantities.items())

    if total == 0:
        bill_details = "No items ordered."
    else:
        bill_details += f"\n\nTotal: ${total:.2f}"

    bill_window = tk.Toplevel(root)
    bill_window.title("Bill Details")
    tk.Label(bill_window, text="Bill Amount", font=("Arial", 16, "bold")).pack(pady=10)
    tk.Label(bill_window, text=bill_details, font=("Arial", 12), justify="left").pack(pady=10)
    tk.Button(bill_window, text="Close", command=bill_window.destroy).pack(pady=10)

# Main window
root = tk.Tk()
root.title("Restaurant Management App")
root.geometry("350x350")

tk.Label(root, text="AHMZ Restaurant", font=("Arial", 16, "bold")).pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

items = ["Fries Meal", "Lunch Meal", "Burger Meal", "Pizza Meal", "Cheese Burger", "Drinks"]
entries = {}

for i, item in enumerate(items):
    tk.Label(frame, text=f"{item} (${2 if 'Fries' in item or 'Lunch' in item else 3 if 'Burger' in item else 4 if 'Pizza' in item else 2.5 if 'Cheese' in item else 1}):").grid(row=i, column=0, pady=5, sticky="w")
    entries[item] = tk.Entry(frame)
    entries[item].grid(row=i, column=1, pady=5)

tk.Button(root, text="Place Order", command=calculate_bill).pack(pady=20)

root.mainloop()
