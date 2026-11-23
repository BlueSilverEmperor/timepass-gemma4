import tkinter as tk
from tkinter import messagebox

class Calculator:
    """
    A simple calculator application using tkinter.
    """
    def __init__(self, master):
        """Initializes the calculator GUI."""
        self.master = master
        master.title("Simple Calculator")

        # Variable to hold the current input/expression
        self.current_expression = ""

        # 1. Create the Display Screen
        # We use an Entry widget to show the calculations
        self.display = tk.Entry(
            master, 
            width=20, 
            bd=5, 
            relief=tk.RAISED, 
            font=('Arial', 20),
            justify='right'  # Text aligns right
        )
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

        # Define the layout of the buttons (text and coordinates)
        buttons = [
            ('C', 1, 0), ('/', 1, 3), 
            ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('*', 2, 3),
            ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('-', 3, 3),
            ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('+', 4, 3),
            ('0', 5, 0), ('.', 5, 1), ('=', 5, 2)
        ]

        # 2. Create and Place Buttons
        for (text, row, col) in buttons:
            if text in '0123456789.':
                # Number/Decimal Buttons
                self.create_button(text, row, col)
            elif text in '+-*/':
                # Operator Buttons
                self.create_button(text, row, col)
            elif text == 'C':
                # Clear Button
                self.create_button(text, row, col, command=self.clear_display)
            elif text == '=':
                # Equals Button
                # Note: The '=' button spans 2 columns to make it look better
                self.create_button(text, row, col, command=self.calculate, colspan=2)
        
        # Initialize the display
        self.display.insert(0, "0")

    def create_button(self, text, row, col, command=None, colspan=1):
        """Helper function to create and place a button."""
        
        # Determine the button color/style based on type
        if text in '+-*/=':
            btn_color = '#FF9800'  # Orange for operators
        elif text == 'C':
            btn_color = '#F44336'  # Red for clear
        else:
            btn_color = '#E0E0E0'  # Light gray for numbers

        button = tk.Button(
            self.master, 
            text=text, 
            padx=20, 
            pady=20, 
            font=('Arial', 15, 'bold'),
            bg=btn_color,
            command=lambda: self.button_click(text) if text != '=' else None
        )
        
        # Adjust the command for the '=' button specifically
        if text == '=':
             button = tk.Button(
                self.master, 
                text=text, 
                padx=20, 
                pady=20, 
                font=('Arial', 15, 'bold'),
                bg='#4CAF50', # Green for equals
                command=self.calculate
            )

        # Grid placement
        button.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=5, pady=5)

    def button_click(self, value):
        """Handles clicks for number and operator buttons."""
        
        # If the current display is '0' and the new input is not '.', 
        # replace the '0' instead of adding to it.
        if self.display.get() == "0" and value not in ['+', '-', '*', '/', '.']:
            self.current_expression = value
        else:
            self.current_expression += value
            
        # Update the display with the current expression
        self.update_display()

    def clear_display(self):
        """Resets the calculator state."""
        self.current_expression = ""
        self.display.delete(0, tk.END)
        self.display.insert(0, "0")

    def update_display(self):
        """Refreshes the display entry widget."""
        self.display.delete(0, tk.END)
        self.display.insert(0, self.current_expression)

    def calculate(self):
        """Evaluates the expression when '=' is pressed."""
        try:
            # Use the built-in eval() function to compute the result
            # NOTE: In real-world apps, using eval() can be dangerous if input is untrusted.
            # For a simple calculator, it's acceptable.
            result = str(eval(self.current_expression))
            
            # Update state and display
            self.current_expression = result
            self.display.delete(0, tk.END)
            self.display.insert(0, result)

        except ZeroDivisionError:
            # Handles division by zero
            messagebox.showerror("Error", "Cannot divide by zero.")
            self.current_expression = ""
            self.display.delete(0, tk.END)
            self.display.insert(0, "Error")
        except SyntaxError:
            # Handles invalid input expressions (e.g., "5++")
            messagebox.showerror("Error", "Invalid input.")
            self.current_expression = ""
            self.display.delete(0, tk.END)
            self.display.insert(0, "Error")
        except Exception as e:
            # Catch any other unexpected errors
            messagebox.showerror("Error", f"An unexpected error occurred: {e}")
            self.current_expression = ""
            self.display.delete(0, tk.END)
            self.display.insert(0, "Error")

# --- Main Execution ---
if __name__ == "__main__":
    root = tk.Tk()
    # Set a minimum size for better appearance
    root.resizable(False, False)
    app = Calculator(root)
    root.mainloop()
