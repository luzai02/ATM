# ATM System - 体系结构单人作业

A comprehensive ATM (Automated Teller Machine) system implemented in Python demonstrating object-oriented design and software architecture principles.

## System Architecture

The system is organized into three main components:

### 1. Account Module (`account.py`)
Manages individual bank account operations:
- Account creation and initialization
- PIN verification
- Balance management
- Deposit operations
- Withdrawal operations
- Transfer operations
- Transaction history tracking

### 2. ATM Controller (`atm.py`)
Central controller managing ATM operations:
- Account database management
- User authentication
- Session management
- Transaction processing
- Security controls

### 3. Main Application (`main.py`)
User interface layer:
- Interactive menu system
- User input handling
- Display formatting
- Demo account initialization

## Features

- **User Authentication**: Secure PIN-based login system
- **Balance Inquiry**: Check current account balance
- **Deposit**: Add funds to account
- **Withdraw**: Remove funds from account with balance verification
- **Transfer**: Move funds between accounts
- **Transaction History**: View recent account transactions
- **Multiple Accounts**: Support for multiple user accounts
- **Error Handling**: Comprehensive input validation and error messages

## Installation

No external dependencies required. The system uses Python standard library only.

Requirements:
- Python 3.6 or higher

## Usage

### Running the Application

```bash
python main.py
```

### Demo Accounts

The system comes with three pre-configured demo accounts:

| Account Number | PIN  | Balance    | Name           |
|---------------|------|------------|----------------|
| 1001          | 1234 | $1,000.00  | Alice Smith    |
| 1002          | 5678 | $500.00    | Bob Johnson    |
| 1003          | 9012 | $2,000.00  | Carol Williams |

### Main Menu Options

1. **Check Balance** - View current account balance
2. **Deposit** - Add money to your account
3. **Withdraw** - Remove money from your account
4. **Transfer** - Send money to another account
5. **Transaction History** - View recent transactions
6. **Logout** - Return to login screen
0. **Exit** - Close the application

## Testing

The project includes comprehensive unit tests for all components.

### Running Tests

Run all tests:
```bash
python -m unittest discover
```

Run specific test modules:
```bash
python -m unittest test_account.py
python -m unittest test_atm.py
```

Run with verbose output:
```bash
python -m unittest test_account.py -v
python -m unittest test_atm.py -v
```

### Test Coverage

- **Account Module Tests** (`test_account.py`): 13 test cases
  - Account creation and initialization
  - PIN verification (correct and incorrect)
  - Deposit operations (positive, negative, zero amounts)
  - Withdrawal operations (valid, insufficient funds, negative)
  - Transfer operations (valid, insufficient funds, negative)
  - Transaction history tracking

- **ATM Controller Tests** (`test_atm.py`): 17 test cases
  - Account management
  - Authentication (success, wrong PIN, non-existent account)
  - Session management (login, logout)
  - Balance inquiry (authenticated and non-authenticated)
  - Deposit operations (authenticated and non-authenticated)
  - Withdrawal operations (authenticated and non-authenticated)
  - Transfer operations (authenticated, non-existent target, same account)
  - Transaction history retrieval

## Design Principles

### Object-Oriented Design
- **Encapsulation**: Account balance and PIN are private attributes
- **Separation of Concerns**: Clear separation between data (Account), business logic (ATM), and presentation (main)
- **Single Responsibility**: Each class has one primary responsibility

### Security Features
- PIN-based authentication
- Private account data
- Session management
- Maximum login attempt limits

### Error Handling
- Input validation for all operations
- Meaningful error messages
- Balance verification for withdrawals and transfers
- Account existence verification for transfers

## Project Structure

```
ATM/
├── README.md           # This file
├── account.py          # Account class and operations
├── atm.py             # ATM controller class
├── main.py            # Main application with UI
├── test_account.py    # Unit tests for Account class
└── test_atm.py        # Unit tests for ATM class
```

## Example Session

```
==================================================
     WELCOME TO THE ATM SYSTEM
==================================================
Demo accounts created:
  Account: 1001, PIN: 1234, Balance: $1000.00 (Alice Smith)
  Account: 1002, PIN: 5678, Balance: $500.00 (Bob Johnson)
  Account: 1003, PIN: 9012, Balance: $2000.00 (Carol Williams)

==================================================
           ATM LOGIN
==================================================
Enter account number: 1001
Enter PIN: 1234

✓ Welcome, Alice Smith!

==================================================
           ATM SYSTEM MAIN MENU
==================================================
1. Check Balance
2. Deposit
3. Withdraw
4. Transfer
5. Transaction History
6. Logout
0. Exit
==================================================
Enter your choice: 1

✓ Current balance: $1000.00
```

## Future Enhancements

Possible improvements for future versions:
- Database persistence (SQLite, PostgreSQL)
- Multi-currency support
- Interest calculation
- Statement generation
- PIN change functionality
- Account creation through UI
- Transaction limits and daily caps
- Enhanced security (password hashing, encryption)
- Web or GUI interface
- Receipt printing

## License

This project is created as an educational assignment for computer architecture coursework.

## Author

Individual assignment for 体系结构 (Computer Architecture) course.