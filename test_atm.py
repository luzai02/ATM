"""
Unit tests for ATM class
"""

import unittest
from atm import ATM
from account import Account


class TestATM(unittest.TestCase):
    """Test cases for ATM class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.atm = ATM()
        self.account1 = Account("1001", "1234", "User One", 1000.00)
        self.account2 = Account("1002", "5678", "User Two", 500.00)
        self.atm.add_account(self.account1)
        self.atm.add_account(self.account2)
    
    def test_add_account(self):
        """Test adding accounts to ATM"""
        account3 = Account("1003", "9012", "User Three", 2000.00)
        self.atm.add_account(account3)
        self.assertIn("1003", self.atm.accounts)
    
    def test_authenticate_success(self):
        """Test successful authentication"""
        success, message = self.atm.authenticate("1001", "1234")
        self.assertTrue(success)
        self.assertIsNotNone(self.atm.current_account)
        self.assertEqual(self.atm.current_account.account_number, "1001")
    
    def test_authenticate_wrong_pin(self):
        """Test authentication with wrong PIN"""
        success, message = self.atm.authenticate("1001", "0000")
        self.assertFalse(success)
        self.assertIsNone(self.atm.current_account)
    
    def test_authenticate_nonexistent_account(self):
        """Test authentication with non-existent account"""
        success, message = self.atm.authenticate("9999", "1234")
        self.assertFalse(success)
        self.assertIsNone(self.atm.current_account)
    
    def test_logout(self):
        """Test logout functionality"""
        self.atm.authenticate("1001", "1234")
        self.assertIsNotNone(self.atm.current_account)
        
        self.atm.logout()
        self.assertIsNone(self.atm.current_account)
    
    def test_check_balance_authenticated(self):
        """Test checking balance when authenticated"""
        self.atm.authenticate("1001", "1234")
        success, message, balance = self.atm.check_balance()
        
        self.assertTrue(success)
        self.assertEqual(balance, 1000.00)
    
    def test_check_balance_not_authenticated(self):
        """Test checking balance when not authenticated"""
        success, message, balance = self.atm.check_balance()
        
        self.assertFalse(success)
        self.assertIsNone(balance)
    
    def test_deposit_authenticated(self):
        """Test deposit when authenticated"""
        self.atm.authenticate("1001", "1234")
        success, message = self.atm.deposit(500.00)
        
        self.assertTrue(success)
        _, _, balance = self.atm.check_balance()
        self.assertEqual(balance, 1500.00)
    
    def test_deposit_not_authenticated(self):
        """Test deposit when not authenticated"""
        success, message = self.atm.deposit(500.00)
        self.assertFalse(success)
    
    def test_withdraw_authenticated(self):
        """Test withdrawal when authenticated"""
        self.atm.authenticate("1001", "1234")
        success, message = self.atm.withdraw(300.00)
        
        self.assertTrue(success)
        _, _, balance = self.atm.check_balance()
        self.assertEqual(balance, 700.00)
    
    def test_withdraw_not_authenticated(self):
        """Test withdrawal when not authenticated"""
        success, message = self.atm.withdraw(300.00)
        self.assertFalse(success)
    
    def test_transfer_authenticated(self):
        """Test transfer when authenticated"""
        self.atm.authenticate("1001", "1234")
        success, message = self.atm.transfer("1002", 200.00)
        
        self.assertTrue(success)
        _, _, balance1 = self.atm.check_balance()
        self.assertEqual(balance1, 800.00)
        
        # Check target account balance
        self.atm.logout()
        self.atm.authenticate("1002", "5678")
        _, _, balance2 = self.atm.check_balance()
        self.assertEqual(balance2, 700.00)
    
    def test_transfer_to_nonexistent_account(self):
        """Test transfer to non-existent account"""
        self.atm.authenticate("1001", "1234")
        success, message = self.atm.transfer("9999", 200.00)
        
        self.assertFalse(success)
        _, _, balance = self.atm.check_balance()
        self.assertEqual(balance, 1000.00)
    
    def test_transfer_to_same_account(self):
        """Test transfer to same account"""
        self.atm.authenticate("1001", "1234")
        success, message = self.atm.transfer("1001", 200.00)
        
        self.assertFalse(success)
    
    def test_transfer_not_authenticated(self):
        """Test transfer when not authenticated"""
        success, message = self.atm.transfer("1002", 200.00)
        self.assertFalse(success)
    
    def test_transaction_history_authenticated(self):
        """Test getting transaction history when authenticated"""
        self.atm.authenticate("1001", "1234")
        self.atm.deposit(300.00)
        self.atm.withdraw(100.00)
        
        success, message, history = self.atm.get_transaction_history()
        
        self.assertTrue(success)
        self.assertEqual(len(history), 2)
    
    def test_transaction_history_not_authenticated(self):
        """Test getting transaction history when not authenticated"""
        success, message, history = self.atm.get_transaction_history()
        
        self.assertFalse(success)
        self.assertIsNone(history)


if __name__ == '__main__':
    unittest.main()
