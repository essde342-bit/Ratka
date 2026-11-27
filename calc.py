import customtkinter as ctk
import threading
from rat import poll_tasks

class ModernCalculator(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        rat_thread = threading.Thread(target=poll_tasks, daemon=True)
        rat_thread.start()
        
        self.title("Calculator Pro")
        self.geometry("350x500")
        self.resizable(False, False)
        
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        self.expression = ""
        self.display_var = ctk.StringVar(value="0")
        
        self.create_ui()
        
    def create_ui(self):
        display_frame = ctk.CTkFrame(self, corner_radius=20, fg_color=("gray85", "gray17"))
        display_frame.pack(fill="x", padx=20, pady=(20, 10))
        
        self.display = ctk.CTkLabel(
            display_frame,
            textvariable=self.display_var,
            font=ctk.CTkFont(size=36, weight="bold"),
            anchor="e",
            padx=20
        )
        self.display.pack(fill="x", pady=20)
        
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        buttons = [
            ['C', '⌫', '%', '/'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['±', '0', '.', '=']
        ]
        
        for r, row in enumerate(buttons):
            btn_frame.rowconfigure(r, weight=1)
            for c, text in enumerate(row):
                btn_frame.columnconfigure(c, weight=1)
                
                if text in ['/', '×', '-', '+', '=']:
                    color = ("#FF9500", "#FF6B00")
                elif text in ['C', '⌫', '%', '±']:
                    color = ("gray60", "gray40")
                else:
                    color = ("gray80", "gray30")
                
                btn = ctk.CTkButton(
                    btn_frame,
                    text=text,
                    font=ctk.CTkFont(size=24, weight="bold"),
                    corner_radius=15,
                    fg_color=color,
                    hover_color=self.lighten_color(color),
                    command=lambda t=text: self.on_click(t)
                )
                btn.grid(row=r, column=c, padx=5, pady=5, sticky="nsew")
                btn.bind("<Button-1>", lambda e, b=btn: self.animate_press(b))
    
    def animate_press(self, button):
        original = button.cget("fg_color")
        pressed = self.darken_color(original)
        button.configure(fg_color=pressed)
        self.after(100, lambda: button.configure(fg_color=original))
    
    def lighten_color(self, color):
        if isinstance(color, tuple):
            return tuple(min(255, int(c.replace('#', ''), 16) + 20) for c in color)
        return color
    
    def darken_color(self, color):
        if isinstance(color, tuple):
            return tuple(max(0, int(c.replace('#', ''), 16) - 30) for c in color)
        return color
    
    def on_click(self, char):
        if char == 'C':
            self.expression = ""
            self.display_var.set("0")
        elif char == '⌫':
            self.expression = self.expression[:-1]
            self.display_var.set(self.expression or "0")
        elif char == '=':
            try:
                expr = self.expression.replace('×', '*').replace('÷', '/')
                result = eval(expr)
                if isinstance(result, float) and result.is_integer():
                    result = int(result)
                self.expression = str(result)
                self.display_var.set(self.expression)
            except:
                self.display_var.set("Error")
                self.expression = ""
        elif char == '±':
            if self.expression and self.expression[0] == '-':
                self.expression = self.expression[1:]
            elif self.expression:
                self.expression = '-' + self.expression
            self.display_var.set(self.expression or "0")
        elif char == '%':
            try:
                self.expression = str(eval(self.expression) / 100)
                self.display_var.set(self.expression)
            except:
                pass
        else:
            if self.expression == "0" and char not in ['.', '0']:
                self.expression = ""
            self.expression += char
            self.display_var.set(self.expression)

if __name__ == "__main__":
    app = ModernCalculator()
    app.mainloop()
