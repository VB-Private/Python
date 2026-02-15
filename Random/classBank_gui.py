import tkinter as tk
from tkinter import messagebox
import datetime

class BankAccount:
    def __init__(self, holder ,balance = 0) -> None:
        self.balance = balance
        self.history = []  # List of transaction dictionaries
        self.account = holder

    def deposit(self, amount):
        self.balance += amount
        timestamp = datetime.datetime.now().strftime("%H:%M") # Short time format
        
        transaction = {
            "type": "DEPOSIT",
            "amount": amount,
            "timestamp": timestamp,
            "balance_after": self.balance
        }
        self.history.append(transaction)
        return f"Deposited ${amount:.2f}"

    def withdraw(self, amount):
        if amount > self.balance:
            return f"Insufficient funds!"
        
        self.balance -= amount
        timestamp = datetime.datetime.now().strftime("%H:%M")
        
        transaction = {
            "type": "WITHDRAW",
            "amount": amount,
            "timestamp": timestamp,
            "balance_after": self.balance
        }
        self.history.append(transaction)
        return f"Withdrew ${amount:.2f}"

    def checkBalance(self):
        return f"${self.balance:.2f}"

class BankSystem:
    def __init__(self) -> None:
        self.accounts = {} 

    def get_account(self, holder):
        return self.accounts.get(holder, None)

    def create_account(self, balance, holder):
        self.accounts[holder] = BankAccount(holder, balance) #name as the key and Bank object as the values

class BankGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Bank System")
        self.root.geometry("360x600")
        self.root.resizable(False, False)
        
        # Modern Color Palette (Dark Theme)
        self.colors = {
            "bg": "#1e1e2e",        # Deep dark blue/gray
            "card": "#313244",      # Lighter card bg
            "text": "#cdd6f4",      # Soft white text
            "subtext": "#a6adc8",   # Gray subtext
            "green": "#a6e3a1",     # Soft Green
            "red": "#f38ba8",       # Soft Red
            "input": "#45475a",     # Input field bg
            "button_text": "#11111b" # Dark text for buttons
        }
        
        self.root.configure(bg=self.colors["bg"])
        self.bank_system = BankSystem()
        self.current_account = None

        # Main Layout Container
        self.main_frame = tk.Frame(root, bg=self.colors["bg"])
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        self.show_login_screen()

    def clear_screen(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def show_login_screen(self):
        self.clear_screen()
        
        # Login Container
        login_frame = tk.Frame(self.main_frame, bg=self.colors["bg"], padx=20, pady=40)
        login_frame.pack(fill=tk.BOTH, expand=True)

        # Title
        tk.Label(
            login_frame, 
            text="Welcome to\nBank System", 
            font=("Segoe UI", 24, "bold"), 
            bg=self.colors["bg"], 
            fg=self.colors["text"],
            justify="center"
        ).pack(pady=(0, 40))

        # Input Label
        tk.Label(
            login_frame, 
            text="Enter Account Name", 
            font=("Segoe UI", 10, "bold"), 
            bg=self.colors["bg"], 
            fg=self.colors["subtext"]
        ).pack(anchor="w", pady=(0, 5))

        # Name Entry
        self.name_entry = tk.Entry(
            login_frame, 
            font=("Segoe UI", 14), 
            bg=self.colors["input"], 
            fg=self.colors["text"],
            insertbackground="white",
            relief="flat",
            justify="center"
        )
        self.name_entry.pack(fill=tk.X, pady=(0, 20), ipady=8)
        self.name_entry.bind('<Return>', lambda e: self.login())

        # Login Button
        tk.Button(
            login_frame,
            text="Login / Create Account",
            font=("Segoe UI", 12, "bold"),
            bg=self.colors["green"],
            fg=self.colors["button_text"],
            relief="flat",
            cursor="hand2",
            command=self.login
        ).pack(fill=tk.X, ipady=5)

        # Message Label
        self.login_message = tk.Label(
            login_frame,
            text="",
            font=("Segoe UI", 9),
            bg=self.colors["bg"],
            fg=self.colors["red"]
        )
        self.login_message.pack(pady=10)

    def login(self):
        name = self.name_entry.get().strip()
        if not name:
            self.login_message.config(text="Please enter a name")
            return

        account = self.bank_system.get_account(name)
        if not account:
            self.bank_system.create_account(0, name)
            account = self.bank_system.get_account(name)
        
        self.current_account = account
        self.show_account_screen()

    def show_account_screen(self):
        self.clear_screen()
        
        # Account Frame Container
        content_frame = tk.Frame(self.main_frame, bg=self.colors["bg"], padx=20, pady=20)
        content_frame.pack(fill=tk.BOTH, expand=True)

        # Header with Logout
        header_frame = tk.Frame(content_frame, bg=self.colors["bg"])
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(
            header_frame,
            text=f"Hello, {self.current_account.account}",
            font=("Segoe UI", 14, "bold"),
            bg=self.colors["bg"],
            fg=self.colors["text"]
        ).pack(side=tk.LEFT)
        
        tk.Button(
            header_frame,
            text="Logout",
            font=("Segoe UI", 9),
            bg=self.colors["card"],
            fg=self.colors["text"],
            relief="flat",
            cursor="hand2",
            command=self.show_login_screen
        ).pack(side=tk.RIGHT)

        # --- 1. Balance Card Section ---
        self.balance_card = tk.Frame(content_frame, bg=self.colors["card"], padx=20, pady=15)
        self.balance_card.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(
            self.balance_card, 
            text="Total Balance", 
            font=("Segoe UI", 10), 
            bg=self.colors["card"], 
            fg=self.colors["subtext"]
        ).pack(anchor="w")
        
        self.balance_value = tk.Label(
            self.balance_card, 
            text=f"${self.current_account.balance:.2f}", 
            font=("Segoe UI", 26, "bold"), 
            bg=self.colors["card"], 
            fg=self.colors["green"]
        )
        self.balance_value.pack(anchor="w")

        # --- 2. Action Section ---
        tk.Label(
            content_frame, 
            text="Enter Amount", 
            font=("Segoe UI", 10, "bold"), 
            bg=self.colors["bg"], 
            fg=self.colors["text"]
        ).pack(anchor="w", pady=(0, 5))
        
        self.amount_entry = tk.Entry(
            content_frame, 
            font=("Segoe UI", 16), 
            bg=self.colors["input"], 
            fg=self.colors["text"],
            insertbackground="white", # Cursor color
            relief="flat",
            justify="center"
        )
        self.amount_entry.pack(fill=tk.X, pady=(0, 15), ipady=8)
        self.amount_entry.bind('<Return>', lambda e: self.deposit_money())
        
        # Buttons Container
        btn_frame = tk.Frame(content_frame, bg=self.colors["bg"])
        btn_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.deposit_btn = tk.Button(
            btn_frame,
            text="⬇ Deposit",
            font=("Segoe UI", 11, "bold"),
            bg=self.colors["green"],
            fg=self.colors["button_text"],
            relief="flat",
            cursor="hand2",
            command=self.deposit_money
        )
        self.deposit_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5), ipady=5)
        
        self.withdraw_btn = tk.Button(
            btn_frame,
            text="⬆ Withdraw",
            font=("Segoe UI", 11, "bold"),
            bg=self.colors["red"],
            fg=self.colors["button_text"],
            relief="flat",
            cursor="hand2",
            command=self.withdraw_money
        )
        self.withdraw_btn.pack(side=tk.RIGHT, expand=True, fill=tk.X, padx=(5, 0), ipady=5)

        # Status Message (Small and subtle)
        self.message_label = tk.Label(
            content_frame,
            text="",
            font=("Segoe UI", 9),
            bg=self.colors["bg"],
            fg=self.colors["subtext"]
        )
        self.message_label.pack(pady=(0, 15))

        # --- 3. History Section ---
        tk.Label(
            content_frame, 
            text="Recent Transactions", 
            font=("Segoe UI", 10, "bold"), 
            bg=self.colors["bg"], 
            fg=self.colors["text"]
        ).pack()
        
        # Container for list
        history_frame = tk.Frame(content_frame, bg=self.colors["card"])
        history_frame.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbar
        scrollbar = tk.Scrollbar(history_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.history_list = tk.Text(
            history_frame,
            font=("Consolas", 10),
            bg=self.colors["card"],
            fg=self.colors["text"],
            relief="flat",
            selectbackground=self.colors["input"],
            padx=10,
            pady=10,
            state=tk.DISABLED,
            yscrollcommand=scrollbar.set,
            spacing1=5 # Spacing between lines
        )
        self.history_list.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.history_list.yview)
        
        # Initial State
        self.update_history_display()

    def get_amount(self):
        try:
            val = self.amount_entry.get()
            if not val: return None
            amount = float(val)
            if amount <= 0:
                self.message_label.config(text="Amount must be positive", fg=self.colors["red"])
                return None
            return amount
        except ValueError:
            self.message_label.config(text="Invalid number", fg=self.colors["red"])
            return None

    def deposit_money(self):
        amount = self.get_amount()
        if amount:
            msg = self.current_account.deposit(amount)
            self.finish_transaction(msg, self.colors["green"])

    def withdraw_money(self):
        amount = self.get_amount()
        if amount:
            msg = self.current_account.withdraw(amount)
            if "Insufficient" in msg:
                self.finish_transaction(msg, self.colors["red"])
            else:
                self.finish_transaction(msg, self.colors["red"])

    def finish_transaction(self, msg, color):
        self.balance_value.config(text=f"${self.current_account.balance:.2f}")
        self.message_label.config(text=msg, fg=color)
        self.amount_entry.delete(0, tk.END)
        self.update_history_display()

    def update_history_display(self):
        self.history_list.config(state=tk.NORMAL)
        self.history_list.delete(1.0, tk.END)
        
        if not self.current_account.history:
            self.history_list.insert(tk.END, "No transactions yet.")
        else:
            # Show latest first (reverse order)
            for t in reversed(self.current_account.history):
                symbol = "+" if t["type"] == "DEPOSIT" else "-"
                color_tag = "green" if t["type"] == "DEPOSIT" else "red"
                
                # Format:  + $100.00   14:30
                line = f"{symbol} ${t['amount']:<10.2f} {t['timestamp']}\n"
                
                self.history_list.insert(tk.END, line, color_tag)
                
        # Configure colors for tags
        self.history_list.tag_config("green", foreground=self.colors["green"])
        self.history_list.tag_config("red", foreground=self.colors["red"])
        
        self.history_list.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = BankGUI(root)
    root.mainloop()
