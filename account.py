"""
Account Module - Manages individual bank accounts
"""


class Account:
    """Represents a bank account with basic operations"""
    
    def __init__(self, account_number, pin, holder_name, initial_balance=0):
        """
        Initialize a new account
        
        Args:
            account_number (str): Unique account identifier
            pin (str): Personal identification number
            holder_name (str): Account holder's name
            initial_balance (float): Starting balance (default: 0)
        """
        self.account_number = account_number
        self._pin = pin  # Private attribute
        self.holder_name = holder_name
        self._balance = initial_balance
        self.transaction_history = []
    
    def verify_pin(self, pin):
        """
        Verify if the provided PIN matches
        
        Args:
            pin (str): PIN to verify
            
        Returns:
            bool: True if PIN matches, False otherwise
        """
        return self._pin == pin
    
    def get_balance(self):
        """
        Get current account balance
        
        Returns:
            float: Current balance
        """
        return self._balance
    
    def deposit(self, amount):
        """
        Deposit money into the account
        
        Args:
            amount (float): Amount to deposit
            
        Returns:
            tuple: (success: bool, message: str)
        """
        if amount <= 0:
            return False, "Deposit amount must be positive"
        
        self._balance += amount
        self.transaction_history.append(f"Deposit: +${amount:.2f}")
        return True, f"Successfully deposited ${amount:.2f}"
    
    def withdraw(self, amount):
        """
        Withdraw money from the account
        
        Args:
            amount (float): Amount to withdraw
            
        Returns:
            tuple: (success: bool, message: str)
        """
        if amount <= 0:
            return False, "Withdrawal amount must be positive"
        
        if amount > self._balance:
            return False, "Insufficient funds"
        
        self._balance -= amount
        self.transaction_history.append(f"Withdrawal: -${amount:.2f}")
        return True, f"Successfully withdrew ${amount:.2f}"
    
    def transfer(self, target_account, amount):
        """
        Transfer money to another account
        
        Args:
            target_account (Account): Destination account
            amount (float): Amount to transfer
            
        Returns:
            tuple: (success: bool, message: str)
        """
        if amount <= 0:
            return False, "Transfer amount must be positive"
        
        if amount > self._balance:
            return False, "Insufficient funds"
        
        self._balance -= amount
        target_account._balance += amount
        
        self.transaction_history.append(
            f"Transfer to {target_account.account_number}: -${amount:.2f}"
        )
        target_account.transaction_history.append(
            f"Transfer from {self.account_number}: +${amount:.2f}"
        )
        
        return True, f"Successfully transferred ${amount:.2f} to account {target_account.account_number}"
    
    def get_transaction_history(self, limit=10):
        """
        Get recent transaction history
        
        Args:
            limit (int): Maximum number of transactions to return
            
        Returns:
            list: Recent transactions
        """
        return self.transaction_history[-limit:]
