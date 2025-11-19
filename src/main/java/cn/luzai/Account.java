package cn.luzai;

public class Account {
    // 账户状态枚举
    public enum AccountStatus {
        NORMAL, FROZEN
    }

    // 属性
    private String accountId;    // 账户ID
    private String cardNumber;   // 关联银行卡号
    private double balance;      // 账户余额
    private String password;     // 密码
    private String phone;        // 绑定手机号
    private AccountStatus status;// 账户状态

    // 构造方法
    public Account(String accountId, String cardNumber, double balance, String password, String phone, AccountStatus status) {
        this.accountId = accountId;
        this.cardNumber = cardNumber;
        this.balance = balance;
        this.password = password;
        this.phone = phone;
        this.status = status;
    }

    // 验证密码
    public boolean verifyPassword(String inputPwd) {
        // md5加密
        return this.password.equals(inputPwd);
    }

    // 存款
    public boolean deposit(double amount) {
        if (amount <= 0 || this.status != AccountStatus.NORMAL) {
            return false; // 金额非法或账户冻结
        }
        this.balance += amount;
        return true;
    }

    // 取款（依赖出钞机）
    public boolean withdraw(double amount, CashDispenser cashDispenser) {
        if (amount <= 0 || this.status != AccountStatus.NORMAL) {
            return false; // 金额非法或账户冻结
        }
        if (this.balance < amount) {
            return false; // 余额不足
        }
        if (!cashDispenser.checkStock(amount)) {
            return false; // 出钞机库存不足
        }
        this.balance -= amount;
        cashDispenser.dispenseCash(amount);
        return true;
    }

    // 转账
    public boolean transfer(Account targetAccount, double amount) {
        if (amount <= 0 || this.status != AccountStatus.NORMAL || targetAccount.status != AccountStatus.NORMAL) {
            return false; // 金额非法或任一账户冻结
        }
        if (this.balance < amount) {
            return false; // 余额不足
        }
        this.balance -= amount;
        targetAccount.balance += amount;
        return true;
    }

    // 查询余额
    public double queryBalance() {
        return this.balance;
    }

    // 更改密码
    public boolean changePassword(String oldPwd, String newPwd) {
        if (!verifyPassword(oldPwd) || newPwd.length() < 6) {
            return false; // 原密码错误或新密码长度不足
        }
        this.password = newPwd;
        return true;
    }

    // Getter方法（仅暴露必要属性，避免直接修改）
    public String getAccountId() { return accountId; }
    public String getCardNumber() { return cardNumber; }
    public String getPhone() { return phone; }
    public AccountStatus getStatus() { return status; }
}
