"""
ATM Module - Main ATM controller
"""

from account import Account


class ATM:
    """ATM controller class that manages operations and user interactions"""
    
    def __init__(self):
        """Initialize the ATM with empty accounts database"""
        self.accounts = {}  # Dictionary mapping account_number to Account objects
        self.current_account = None
        self.max_pin_attempts = 3
    
    def add_account(self, account):
        """
        Add an account to the ATM system
        
        Args:
            account (Account): Account object to add
        """
        self.accounts[account.account_number] = account
    
    def authenticate(self, account_number, pin):
        """
        Authenticate user with account number and PIN
        
        Args:
            account_number (str): Account number
            pin (str): PIN code
            
        Returns:
            tuple: (success: bool, message: str)
        """
        if account_number not in self.accounts:
            return False, "Account not found"
        
        account = self.accounts[account_number]
        
        if account.verify_pin(pin):
            self.current_account = account
            return True, f"Welcome, {account.holder_name}!"
        else:
            return False, "Invalid PIN"
    
    def logout(self):
        """Logout current user"""
        self.current_account = None
    
    def check_balance(self):
        """
        Check balance of current account
        
        Returns:
            tuple: (success: bool, message: str, balance: float or None)
        """
        if not self.current_account:
            return False, "Not authenticated", None
        
        balance = self.current_account.get_balance()
        return True, f"Current balance: ${balance:.2f}", balance
    
    def deposit(self, amount):
        """
        Deposit money to current account
        
        Args:
            amount (float): Amount to deposit
            
        Returns:
            tuple: (success: bool, message: str)
        """
        if not self.current_account:
            return False, "Not authenticated"
        
        return self.current_account.deposit(amount)
    
    def withdraw(self, amount):
        """
        Withdraw money from current account
        
        Args:
            amount (float): Amount to withdraw
            
        Returns:
            tuple: (success: bool, message: str)
        """
        if not self.current_account:
            return False, "Not authenticated"
        
        return self.current_account.withdraw(amount)
    
    def transfer(self, target_account_number, amount):
        """
        Transfer money to another account
        
        Args:
            target_account_number (str): Target account number
            amount (float): Amount to transfer
            
        Returns:
            tuple: (success: bool, message: str)
        """
        if not self.current_account:
            return False, "Not authenticated"
        
        if target_account_number not in self.accounts:
            return False, "Target account not found"
        
        target_account = self.accounts[target_account_number]
        
        if target_account_number == self.current_account.account_number:
            return False, "Cannot transfer to same account"
        
        return self.current_account.transfer(target_account, amount)
    
    def get_transaction_history(self, limit=10):
        """
        Get transaction history of current account
        
        Args:
            limit (int): Maximum number of transactions
            
        Returns:
            tuple: (success: bool, message: str, history: list or None)
        """
        if not self.current_account:
            return False, "Not authenticated", None
        
        history = self.current_account.get_transaction_history(limit)
        return True, "Transaction history retrieved", history
