import os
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


# Main game loop
def main():
    os.system('cls')  # Clear screen at start
    print("=" * 40)
    print("Welcome to the Bank Terminal!")
    print("=" * 40)
    
    bank_system = BankSystem()
    holder = input("Enter account holder name: ").strip()
    bank_system.create_account(0, holder)
    account = bank_system.get_account(holder)
    
    while True:
        os.system('cls')  # Clear screen (use 'clear' on Linux/Mac)
        print(f"\n--- Bank Menu ({account.account}) ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Switch Account")
        print("5. Exit")
        print("-" * 40)
        
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == "1":
            try:
                amount = float(input("Enter amount to deposit: "))
                if amount <= 0:
                    print("Amount must be positive!")
                else:
                    print(account.deposit(amount))

            except ValueError:
                print("Invalid amount! Please enter a number.")
            input("\nPress Enter to continue...")
        
        elif choice == "2":
            try:
                amount = float(input("Enter amount to withdraw: "))
                if amount <= 0:
                    print("Amount must be positive!")
                else:
                    print(account.withdraw(amount))
            except ValueError:
                print("Invalid amount! Please enter a number.")
            input("\nPress Enter to continue...")
        
        elif choice == "3":
            print(account.checkBalance())
            input("\nPress Enter to continue...")

        elif choice == "4":
            new_holder = input("Enter account holder name: ").strip()
            existing = bank_system.get_account(new_holder)
            if existing:
                account = existing
                print(f"Switched to account: {new_holder}")
            else:
                bank_system.create_account(0, new_holder)
                account = bank_system.get_account(new_holder)
                print(f"Created new account for: {new_holder}")
            input("\nPress Enter to continue...")
        
        elif choice == "5":
            print("\nThank you for using Bank Terminal!")
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice! Please enter 1-5.")
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
