import tkinter as tk
from tkinter import ttk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python 计算器")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        self.create_widgets()
        
    def create_widgets(self):
        self.display_frame = ttk.Frame(self.root, padding=10)
        self.display_frame.pack(fill=tk.X)
        
        self.history_label = ttk.Label(
            self.display_frame, 
            text="", 
            font=('Arial', 12), 
            anchor='e',
            foreground='#888888'
        )
        self.history_label.pack(fill=tk.X, pady=(0, 5))
        
        self.display_var = tk.StringVar()
        self.display = ttk.Entry(
            self.display_frame, 
            textvariable=self.display_var,
            font=('Arial', 28),
            justify='right',
            state='readonly'
        )
        self.display.pack(fill=tk.X, ipady=15)
        
        self.buttons_frame = ttk.Frame(self.root, padding=10)
        self.buttons_frame.pack(fill=tk.BOTH, expand=True)
        
        buttons = [
            ('C', 'clear', '#ff9f43'),
            ('%', 'operator', '#6c5ce7'),
            ('/', 'operator', '#6c5ce7'),
            ('×', 'operator', '#6c5ce7'),
            ('7', 'number', '#2d3436'),
            ('8', 'number', '#2d3436'),
            ('9', 'number', '#2d3436'),
            ('-', 'operator', '#6c5ce7'),
            ('4', 'number', '#2d3436'),
            ('5', 'number', '#2d3436'),
            ('6', 'number', '#2d3436'),
            ('+', 'operator', '#6c5ce7'),
            ('1', 'number', '#2d3436'),
            ('2', 'number', '#2d3436'),
            ('3', 'number', '#2d3436'),
            ('=', 'equal', '#00b894'),
            ('(', 'function', '#636e72'),
            ('0', 'number', '#2d3436'),
            ('.', 'function', '#636e72'),
            (')', 'function', '#636e72'),
        ]
        
        row = 0
        col = 0
        
        for text, btn_type, color in buttons:
            if btn_type == 'equal':
                btn = ttk.Button(
                    self.buttons_frame,
                    text=text,
                    command=lambda t=text: self.on_button_click(t),
                    style='Equal.TButton'
                )
                btn.grid(row=row, column=col, columnspan=2, sticky='nsew', padx=5, pady=5)
                col += 2
            else:
                btn = ttk.Button(
                    self.buttons_frame,
                    text=text,
                    command=lambda t=text: self.on_button_click(t),
                    style=f'{btn_type.capitalize()}.TButton'
                )
                btn.grid(row=row, column=col, sticky='nsew', padx=5, pady=5)
                col += 1
            
            if col > 3:
                col = 0
                row += 1
        
        for i in range(4):
            self.buttons_frame.grid_columnconfigure(i, weight=1)
        for i in range(5):
            self.buttons_frame.grid_rowconfigure(i, weight=1)
        
        self.style.configure('Number.TButton', font=('Arial', 18), foreground='white')
        self.style.map('Number.TButton', background=[('active', '#4a4a4a')])
        
        self.style.configure('Operator.TButton', font=('Arial', 18), foreground='white')
        self.style.map('Operator.TButton', background=[('active', '#8e7cc3')])
        
        self.style.configure('Function.TButton', font=('Arial', 18), foreground='white')
        self.style.map('Function.TButton', background=[('active', '#7a848a')])
        
        self.style.configure('Clear.TButton', font=('Arial', 18), foreground='white')
        self.style.map('Clear.TButton', background=[('active', '#ffbe76')])
        
        self.style.configure('Equal.TButton', font=('Arial', 18), foreground='white')
        self.style.map('Equal.TButton', background=[('active', '#55efc4')])
        
        self.style.configure('.', background='#1a1a2e')
        self.display_frame.configure(style='Display.TFrame')
        self.buttons_frame.configure(style='Buttons.TFrame')
        
        self.current_expression = ""
        self.history = ""
    
    def on_button_click(self, char):
        if char == 'C':
            self.current_expression = ""
            self.history = ""
        elif char == '=':
            self.calculate()
            return
        else:
            self.current_expression += char
        
        self.update_display()
    
    def calculate(self):
        if not self.current_expression:
            return
        
        self.history = self.current_expression
        
        try:
            expression = self.current_expression.replace('×', '*')
            result = eval(expression)
            
            if result == float('inf') or result == float('-inf'):
                self.current_expression = "错误"
            elif isinstance(result, complex):
                self.current_expression = "错误"
            else:
                self.current_expression = str(result)
        except ZeroDivisionError:
            self.current_expression = "错误"
        except SyntaxError:
            self.current_expression = "错误"
        except Exception:
            self.current_expression = "错误"
        
        self.update_display()
    
    def update_display(self):
        self.history_label.config(text=self.history)
        self.display_var.set(self.current_expression)

if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()