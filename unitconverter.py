import tkinter as tk
from tkinter import ttk, messagebox
# Function to perform conversion
def convert():
    try:
        value = float(entry_value.get())
        # Get selected units
        from_unit = from_combo.get()
        to_unit = to_combo.get()
        # Dictionary for length units and weight unit
        conversions = {
            "Meter": 1,
            "Kilometer": 1000,
            "Centimeter": 0.01,
            "Gram": 1,
            "Kilogram": 1000
        }
        # Display the conversion result
        result = value * conversions[from_unit] / conversions[to_unit]

        result_label.config(
            text=f"{value} {from_unit} = {round(result, 4)} {to_unit}"
        )
        # Handle valid input
    except:
        messagebox.showerror("Error", "Please enter a valid number!")

# Main Window
root = tk.Tk()
root.title("Unit Converter")
root.geometry("500x350")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="UNIT CONVERTER TOOL",
    font=("Arial", 18, "bold")
)
title.pack(pady=15)

# Input Value
tk.Label(root, text="Enter Value:", font=("Arial", 12)).pack()

entry_value = tk.Entry(root, font=("Arial", 12))
entry_value.pack(pady=5)

# From Unit
tk.Label(root, text="From Unit:", font=("Arial", 12)).pack()

from_combo = ttk.Combobox(
    root,
    values=["Meter", "Kilometer", "Centimeter", "Gram", "Kilogram"]
)
from_combo.pack(pady=5)
from_combo.current(0)

# To Unit
tk.Label(root, text="To Unit:", font=("Arial", 12)).pack()

to_combo = ttk.Combobox(
    root,
    values=["Meter", "Kilometer", "Centimeter", "Gram", "Kilogram"]
)
to_combo.pack(pady=5)
to_combo.current(1)

# Convert Button
convert_btn = tk.Button(
    root,
    text="Convert",
    font=("Arial", 12, "bold"),
    command=convert
)
convert_btn.pack(pady=15)

# Result
result_label = tk.Label(
    root,
    text="Result will appear here",
    font=("Arial", 14, "bold")
)
result_label.pack(pady=10)

root.mainloop()