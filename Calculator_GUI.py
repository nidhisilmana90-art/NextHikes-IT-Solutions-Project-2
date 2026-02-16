import tkinter as tk
from tkinter import messagebox
import math

class SimpleCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Scientific Calculator with History")
        self.root.geometry("600x700")
        self.root.config(bg="#f0f0f0")
        
        self.expression = ""
        self.history_list = []
        self.angle_mode = "deg"  # degrees or radians
        self.memory = 0
        
        self.setup_ui()
    
    def setup_ui(self):
        # Header
        header = tk.Label(self.root, text="Advanced Calculator Pro", font=("Arial", 24, "bold"),
                         bg="#4CAF50", fg="white", pady=10)
        header.pack(fill="x")
        
        # Mode indicator frame
        mode_frame = tk.Frame(self.root, bg="#e0e0e0")
        mode_frame.pack(fill="x", padx=10, pady=5)
        
        self.mode_label = tk.Label(mode_frame, text="Mode: DEG | Memory: 0", 
                                   font=("Arial", 10), bg="#e0e0e0", fg="#333")
        self.mode_label.pack(side="left", padx=10)
        
        mode_btn = tk.Button(mode_frame, text="Toggle DEG/RAD", font=("Arial", 9),
                            command=self.toggle_angle_mode, bg="#2196F3", fg="white")
        mode_btn.pack(side="right", padx=10)
        
        # Display
        self.display = tk.Entry(self.root, font=("Arial", 28), justify="right",
                               bg="white", fg="#333", bd=3)
        self.display.pack(fill="x", padx=10, pady=10)
        
        # History and Memory buttons
        btn_frame = tk.Frame(self.root, bg="#f0f0f0")
        btn_frame.pack(fill="x", padx=10, pady=5)
        
        history_btn = tk.Button(btn_frame, text="History", font=("Arial", 10),
                               command=self.show_history, bg="#2196F3", fg="white")
        history_btn.pack(side="left", padx=5)
        
        mc_btn = tk.Button(btn_frame, text="MC", font=("Arial", 10),
                          command=self.memory_clear, bg="#FF9800", fg="white")
        mc_btn.pack(side="left", padx=5)
        
        mr_btn = tk.Button(btn_frame, text="MR", font=("Arial", 10),
                          command=self.memory_recall, bg="#FF9800", fg="white")
        mr_btn.pack(side="left", padx=5)
        
        m_plus_btn = tk.Button(btn_frame, text="M+", font=("Arial", 10),
                              command=self.memory_add, bg="#FF9800", fg="white")
        m_plus_btn.pack(side="left", padx=5)
        
        m_minus_btn = tk.Button(btn_frame, text="M−", font=("Arial", 10),
                               command=self.memory_subtract, bg="#FF9800", fg="white")
        m_minus_btn.pack(side="left", padx=5)
        
        # Button frame
        button_frame = tk.Frame(self.root, bg="#f0f0f0")
        button_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        buttons = [
            ("sin", 0, 0), ("cos", 0, 1), ("tan", 0, 2), ("π", 0, 3), ("e", 0, 4),
            ("log", 1, 0), ("ln", 1, 1), ("√", 1, 2), ("x²", 1, 3), ("xʸ", 1, 4),
            ("7", 2, 0), ("8", 2, 1), ("9", 2, 2), ("÷", 2, 3), ("%", 2, 4),
            ("4", 3, 0), ("5", 3, 1), ("6", 3, 2), ("×", 3, 3), ("!", 3, 4),
            ("1", 4, 0), ("2", 4, 1), ("3", 4, 2), ("−", 4, 3), ("(", 4, 4),
            ("0", 5, 0), (".", 5, 1), ("=", 5, 2), ("+", 5, 3), (")", 5, 4),
            ("C", 6, 0), ("←", 6, 1), ("±", 6, 2), ("1/x", 6, 3), ("Ans", 6, 4),
        ]
        
        for (text, row, col) in buttons:
            self.create_btn(button_frame, text, row, col)
    
    def create_btn(self, frame, text, row, col):
        if text == "=":
            cmd = self.calculate
            color = "#4CAF50"
        elif text == "C":
            cmd = self.clear
            color = "#f44336"
        elif text == "←":
            cmd = self.backspace
            color = "#FF9800"
        elif text in ["sin", "cos", "tan", "log", "ln", "√"]:
            cmd = lambda t=text: self.trigonometric_op(t)
            color = "#9C27B0"
        elif text in ["x²", "xʸ", "!", "±", "1/x"]:
            cmd = lambda t=text: self.special_op(t)
            color = "#9C27B0"
        elif text in ["π", "e"]:
            cmd = lambda t=text: self.add_constant(t)
            color = "#673AB7"
        elif text in ["÷", "×", "−", "+", "(", ")"]:
            cmd = lambda t=text: self.append_op(t)
            color = "#2196F3"
        elif text == "Ans":
            cmd = self.recall_answer
            color = "#00BCD4"
        elif text == "%":
            cmd = self.percentage
            color = "#2196F3"
        else:
            cmd = lambda t=text: self.append_num(t)
            color = "#757575"
        
        btn = tk.Button(frame, text=text, font=("Arial", 14, "bold"),
                       command=cmd, bg=color, fg="white", bd=0, padx=15, pady=15)
        btn.grid(row=row, column=col, padx=3, pady=3, sticky="nsew")
        
        frame.grid_rowconfigure(row, weight=1)
        frame.grid_columnconfigure(col, weight=1)
    
    def append_num(self, num):
        self.expression += str(num)
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)
    
    def append_op(self, op):
        op = op.replace("÷", "/").replace("×", "*").replace("−", "-")
        self.expression += op
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)
    
    def trigonometric_op(self, op):
        try:
            if op == "sin":
                val = float(self.expression)
                if self.angle_mode == "deg":
                    result = math.sin(math.radians(val))
                else:
                    result = math.sin(val)
                self.history_list.append(f"sin({self.expression}) = {result}")
            elif op == "cos":
                val = float(self.expression)
                if self.angle_mode == "deg":
                    result = math.cos(math.radians(val))
                else:
                    result = math.cos(val)
                self.history_list.append(f"cos({self.expression}) = {result}")
            elif op == "tan":
                val = float(self.expression)
                if self.angle_mode == "deg":
                    result = math.tan(math.radians(val))
                else:
                    result = math.tan(val)
                self.history_list.append(f"tan({self.expression}) = {result}")
            elif op == "log":
                result = math.log10(float(self.expression))
                self.history_list.append(f"log({self.expression}) = {result}")
            elif op == "ln":
                result = math.log(float(self.expression))
                self.history_list.append(f"ln({self.expression}) = {result}")
            elif op == "√":
                result = math.sqrt(float(self.expression))
                self.history_list.append(f"√({self.expression}) = {result}")
            
            self.expression = str(result)
        except Exception as e:
            messagebox.showerror("Error", f"Invalid calculation: {str(e)}")
            self.expression = ""
        
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)
    
    def special_op(self, op):
        try:
            if op == "x²":
                result = float(self.expression) ** 2
                self.history_list.append(f"({self.expression})² = {result}")
                self.expression = str(result)
            elif op == "xʸ":
                self.expression += "**"
            elif op == "!":
                result = math.factorial(int(float(self.expression)))
                self.history_list.append(f"({self.expression})! = {result}")
                self.expression = str(result)
            elif op == "±":
                self.expression = str(-float(self.expression))
            elif op == "1/x":
                result = 1 / float(self.expression)
                self.history_list.append(f"1/({self.expression}) = {result}")
                self.expression = str(result)
        except Exception as e:
            messagebox.showerror("Error", f"Invalid operation: {str(e)}")
            self.expression = ""
        
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)
    
    def add_constant(self, const):
        if const == "π":
            self.expression += str(math.pi)
        elif const == "e":
            self.expression += str(math.e)
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)
    
    def percentage(self):
        try:
            result = float(self.expression) / 100
            self.history_list.append(f"{self.expression}% = {result}")
            self.expression = str(result)
            self.display.delete(0, tk.END)
            self.display.insert(0, self.expression)
        except:
            messagebox.showerror("Error", "Invalid percentage calculation")
    
    def calculate(self):
        try:
            result = eval(self.expression)
            self.history_list.append(f"{self.expression} = {result}")
            self.expression = str(result)
            self.display.delete(0, tk.END)
            self.display.insert(0, self.expression)
            self.last_answer = result
        except:
            messagebox.showerror("Error", "Invalid Expression")
            self.expression = ""
            self.display.delete(0, tk.END)
    
    def recall_answer(self):
        if hasattr(self, 'last_answer'):
            self.expression += str(self.last_answer)
            self.display.delete(0, tk.END)
            self.display.insert(0, self.expression)
    
    def clear(self):
        self.expression = ""
        self.display.delete(0, tk.END)
    
    def backspace(self):
        self.expression = self.expression[:-1]
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)
    
    def toggle_angle_mode(self):
        self.angle_mode = "rad" if self.angle_mode == "deg" else "deg"
        self.mode_label.config(text=f"Mode: {self.angle_mode.upper()} | Memory: {self.memory}")
    
    def memory_clear(self):
        self.memory = 0
        self.mode_label.config(text=f"Mode: {self.angle_mode.upper()} | Memory: {self.memory}")
        messagebox.showinfo("Memory", "Memory Cleared")
    
    def memory_recall(self):
        self.expression = str(self.memory)
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)
    
    def memory_add(self):
        try:
            self.memory += float(self.expression)
            self.mode_label.config(text=f"Mode: {self.angle_mode.upper()} | Memory: {self.memory}")
            messagebox.showinfo("Memory", f"Added to Memory. Memory: {self.memory}")
        except:
            messagebox.showerror("Error", "Invalid value for memory")
    
    def memory_subtract(self):
        try:
            self.memory -= float(self.expression)
            self.mode_label.config(text=f"Mode: {self.angle_mode.upper()} | Memory: {self.memory}")
            messagebox.showinfo("Memory", f"Subtracted from Memory. Memory: {self.memory}")
        except:
            messagebox.showerror("Error", "Invalid value for memory")
    
    def show_history(self):
        if not self.history_list:
            messagebox.showinfo("History", "No calculations yet!")
            return
        
        history_window = tk.Toplevel(self.root)
        history_window.title("Calculation History")
        history_window.geometry("500x400")
        
        listbox = tk.Listbox(history_window, font=("Arial", 11))
        listbox.pack(fill="both", expand=True, padx=10, pady=10)
        
        for item in self.history_list:
            listbox.insert(tk.END, item)

if __name__ == "__main__":
    root = tk.Tk()
    calc = SimpleCalculator(root)
    root.mainloop() 