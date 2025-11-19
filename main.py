"""
Main ATM Application - User Interface
"""

from atm import ATM
from account import Account


def print_menu():
    """Display main menu options"""
    print("\n" + "="*50)
    print("           ATM SYSTEM MAIN MENU")
    print("="*50)
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Transaction History")
    print("6. Logout")
    print("0. Exit")
    print("="*50)


def initialize_demo_accounts(atm):
    """Initialize demo accounts for testing"""
    # Create demo accounts
    account1 = Account("1001", "1234", "Alice Smith", 1000.00)
    account2 = Account("1002", "5678", "Bob Johnson", 500.00)
    account3 = Account("1003", "9012", "Carol Williams", 2000.00)
    
    atm.add_account(account1)
    atm.add_account(account2)
    atm.add_account(account3)
    
    print("Demo accounts created:")
    print("  Account: 1001, PIN: 1234, Balance: $1000.00 (Alice Smith)")
    print("  Account: 1002, PIN: 5678, Balance: $500.00 (Bob Johnson)")
    print("  Account: 1003, PIN: 9012, Balance: $2000.00 (Carol Williams)")


def login(atm):
    """Handle user login"""
    print("\n" + "="*50)
    print("           ATM LOGIN")
    print("="*50)
    
    max_attempts = 3
    attempts = 0
    
    while attempts < max_attempts:
        account_number = input("Enter account number: ").strip()
        pin = input("Enter PIN: ").strip()
        
        success, message = atm.authenticate(account_number, pin)
        
        if success:
            print(f"\n✓ {message}")
            return True
        else:
            attempts += 1
            remaining = max_attempts - attempts
            print(f"\n✗ {message}")
            if remaining > 0:
                print(f"  {remaining} attempt(s) remaining")
    
    print("\nMaximum login attempts exceeded. Exiting...")
    return False


def get_float_input(prompt):
    """Get float input with validation"""
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("✗ Invalid input. Please enter a number.")


def run_atm_session(atm):
    """Run main ATM session after successful login"""
    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()
        
        if choice == '1':
            # Check Balance
            success, message, balance = atm.check_balance()
            if success:
                print(f"\n✓ {message}")
            else:
                print(f"\n✗ {message}")
        
        elif choice == '2':
            # Deposit
            amount = get_float_input("Enter amount to deposit: $")
            success, message = atm.deposit(amount)
            if success:
                print(f"\n✓ {message}")
                _, bal_msg, balance = atm.check_balance()
                print(f"  New balance: ${balance:.2f}")
            else:
                print(f"\n✗ {message}")
        
        elif choice == '3':
            # Withdraw
            amount = get_float_input("Enter amount to withdraw: $")
            success, message = atm.withdraw(amount)
            if success:
                print(f"\n✓ {message}")
                _, bal_msg, balance = atm.check_balance()
                print(f"  New balance: ${balance:.2f}")
            else:
                print(f"\n✗ {message}")
        
        elif choice == '4':
            # Transfer
            target = input("Enter target account number: ").strip()
            amount = get_float_input("Enter amount to transfer: $")
            success, message = atm.transfer(target, amount)
            if success:
                print(f"\n✓ {message}")
                _, bal_msg, balance = atm.check_balance()
                print(f"  New balance: ${balance:.2f}")
            else:
                print(f"\n✗ {message}")
        
        elif choice == '5':
            # Transaction History
            success, message, history = atm.get_transaction_history()
            if success:
                print(f"\n✓ {message}")
                if history:
                    print("\nRecent Transactions:")
                    for i, transaction in enumerate(history, 1):
                        print(f"  {i}. {transaction}")
                else:
                    print("  No transactions yet")
            else:
                print(f"\n✗ {message}")
        
        elif choice == '6':
            # Logout
            atm.logout()
            print("\n✓ Logged out successfully. Goodbye!")
            break
        
        elif choice == '0':
            # Exit
            print("\nThank you for using our ATM. Goodbye!")
            return False
        
        else:
            print("\n✗ Invalid choice. Please try again.")
    
    return True


def main():
    """Main application entry point"""
    print("\n" + "="*50)
    print("     WELCOME TO THE ATM SYSTEM")
    print("="*50)
    
    # Initialize ATM
    atm = ATM()
    initialize_demo_accounts(atm)
    
    # Main application loop
    while True:
        if login(atm):
            continue_running = run_atm_session(atm)
            if not continue_running:
                break
        else:
            break


if __name__ == "__main__":
    main()
