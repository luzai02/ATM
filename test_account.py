"""
Unit tests for Account class
"""

import unittest
from account import Account


class TestAccount(unittest.TestCase):
    """Test cases for Account class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.account = Account("1001", "1234", "Test User", 1000.00)
    
    def test_account_creation(self):
        """Test account initialization"""
        self.assertEqual(self.account.account_number, "1001")
        self.assertEqual(self.account.holder_name, "Test User")
        self.assertEqual(self.account.get_balance(), 1000.00)
    
    def test_verify_pin_correct(self):
        """Test PIN verification with correct PIN"""
        self.assertTrue(self.account.verify_pin("1234"))
    
    def test_verify_pin_incorrect(self):
        """Test PIN verification with incorrect PIN"""
        self.assertFalse(self.account.verify_pin("0000"))
    
    def test_deposit_positive_amount(self):
        """Test depositing positive amount"""
        success, message = self.account.deposit(500.00)
        self.assertTrue(success)
        self.assertEqual(self.account.get_balance(), 1500.00)
    
    def test_deposit_negative_amount(self):
        """Test depositing negative amount (should fail)"""
        success, message = self.account.deposit(-100.00)
        self.assertFalse(success)
        self.assertEqual(self.account.get_balance(), 1000.00)
    
    def test_deposit_zero_amount(self):
        """Test depositing zero amount (should fail)"""
        success, message = self.account.deposit(0)
        self.assertFalse(success)
        self.assertEqual(self.account.get_balance(), 1000.00)
    
    def test_withdraw_valid_amount(self):
        """Test withdrawing valid amount"""
        success, message = self.account.withdraw(300.00)
        self.assertTrue(success)
        self.assertEqual(self.account.get_balance(), 700.00)
    
    def test_withdraw_insufficient_funds(self):
        """Test withdrawing more than balance (should fail)"""
        success, message = self.account.withdraw(1500.00)
        self.assertFalse(success)
        self.assertEqual(self.account.get_balance(), 1000.00)
    
    def test_withdraw_negative_amount(self):
        """Test withdrawing negative amount (should fail)"""
        success, message = self.account.withdraw(-50.00)
        self.assertFalse(success)
        self.assertEqual(self.account.get_balance(), 1000.00)
    
    def test_transfer_valid_amount(self):
        """Test transferring valid amount"""
        target = Account("1002", "5678", "Target User", 500.00)
        success, message = self.account.transfer(target, 200.00)
        
        self.assertTrue(success)
        self.assertEqual(self.account.get_balance(), 800.00)
        self.assertEqual(target.get_balance(), 700.00)
    
    def test_transfer_insufficient_funds(self):
        """Test transferring more than balance (should fail)"""
        target = Account("1002", "5678", "Target User", 500.00)
        success, message = self.account.transfer(target, 1500.00)
        
        self.assertFalse(success)
        self.assertEqual(self.account.get_balance(), 1000.00)
        self.assertEqual(target.get_balance(), 500.00)
    
    def test_transfer_negative_amount(self):
        """Test transferring negative amount (should fail)"""
        target = Account("1002", "5678", "Target User", 500.00)
        success, message = self.account.transfer(target, -100.00)
        
        self.assertFalse(success)
        self.assertEqual(self.account.get_balance(), 1000.00)
        self.assertEqual(target.get_balance(), 500.00)
    
    def test_transaction_history(self):
        """Test transaction history tracking"""
        self.account.deposit(200.00)
        self.account.withdraw(100.00)
        
        history = self.account.get_transaction_history()
        self.assertEqual(len(history), 2)
        self.assertIn("Deposit", history[0])
        self.assertIn("Withdrawal", history[1])


if __name__ == '__main__':
    unittest.main()
