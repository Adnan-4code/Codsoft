import tkinter as tk
from tkinter import messagebox, font

def calculate():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
    except ValueError:
        messagebox.showerror("Input error", "Please enter valid numbers.")
        return

    operation = operation_var.get()

    if operation == "Add":
        result = num1 + num2
        op_symbol = "+"
    elif operation == "Subtract":
        result = num1 - num2
        op_symbol = "-"
    elif operation == "Multiply":
        result = num1 * num2
        op_symbol = "×"
    elif operation == "Divide":
        if num2 == 0:
            messagebox.showerror("Math error", "Cannot divide by zero.")
            return
        result = num1 / num2
        op_symbol = "÷"
    else:
        messagebox.showerror("Operation error", "Please select an operation.")
        return

    #  This updates the label
    label_result.config(text=f"Result: {num1} {op_symbol} {num2} = {result:.4f}")

root = tk.Tk()
root.title("Simple Calculator")

entry_num1 = tk.Entry(root)
entry_num1.pack(pady=5)

entry_num2 = tk.Entry(root)
entry_num2.pack(pady=5)

operation_var = tk.StringVar(value="Operation")
operations = ["Add", "Subtract", "Multiply", "Divide"]
operation_menu = tk.OptionMenu(root, operation_var, *operations)
operation_menu.pack(pady=5)

btn_calculate = tk.Button(root, text="Calculate", command=calculate)
btn_calculate.pack(pady=5)

label_result = tk.Label(root, text="Result: ")
label_result.pack(pady=10)

root.mainloop()
