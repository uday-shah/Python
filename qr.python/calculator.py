import tkinter as tk
from tkinter import messagebox

#  Function to perform calculation
def calculate():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        operation = operation_var.get()

        if operation == "Add":
            result = num1 + num2
        elif operation == "Subtract":
            result = num1 - num2
        elif operation == "Multiply":
            result = num1 * num2
        elif operation == "Divide":
            result = num1 / num2
        else:
            result = "Invalid operation"

        result_label.config(text=f"Result: {result}")

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers.")
    except ZeroDivisionError:
        messagebox.showerror("Math Error", "Cannot divide by zero.")

#  Create main window
root = tk.Tk()
root.title("Uday's Calculator")

#  Input fields
tk.Label(root, text="Enter first number:").grid(row=0, column=0)
entry1 = tk.Entry(root)
entry1.grid(row=0, column=1)

tk.Label(root, text="Enter second number:").grid(row=1, column=0)
entry2 = tk.Entry(root)
entry2.grid(row=1, column=1)

# Operation dropdown
operation_var = tk.StringVar(root)
operation_var.set("Add")  # Default option
operations = ["Add", "Subtract", "Multiply", "Divide"]
tk.OptionMenu(root, operation_var, *operations).grid(row=2, column=1)

#  Calculate button
tk.Button(root, text="Calculate", command=calculate).grid(row=3, column=1)

# Result display
result_label = tk.Label(root, text="Result: ")
result_label.grid(row=4, column=1)

# Run the app
root.mainloop()