package cn.luzai;

import java.util.Scanner;

public class ATMController {
    private CardReader cardReader = new CardReader();
    private ATMScreen atmScreen = new ATMScreen();
    private CashDispenser cashDispenser = new CashDispenser();
    // private SmsService smsService = new SmsService();
    private Account currentAccount; // 当前登录账户
    private Scanner scanner = new Scanner(System.in);

    // 启动ATM流程
    public void start() {
        atmScreen.showMessage("欢迎使用ATM，请插入银行卡");
        // 1. 读取并验证银行卡
        String cardNumber = cardReader.readCard();
        // 模拟从银行系统获取账户
        // 硬编码一个账户用于测试，正常应该要从数据库获取
        currentAccount = getAccountByCardNumber(cardNumber);
        if (currentAccount == null) {
            atmScreen.showMessage("未查询到关联账户");
            cardReader.ejectCard();
            return;
        }
        if (currentAccount.getStatus() == Account.AccountStatus.FROZEN) {
            atmScreen.showMessage("账户已冻结，请联系银行");
            cardReader.ejectCard();
            return;
        }

        // 2. 验证密码（最多3次机会）
        int pwdRetry = 0;
        while (pwdRetry < 3) {
            atmScreen.showMessage("请输入密码（剩余" + (3 - pwdRetry) + "次）");
            String inputPwd = scanner.nextLine();
            if (currentAccount.verifyPassword(inputPwd)) {
                atmScreen.showMessage("密码验证通过");
                break;
            }
            pwdRetry++;
            if (pwdRetry == 3) {
                atmScreen.showMessage("密码错误3次，卡片锁定");
                cardReader.ejectCard();
                return;
            }
            atmScreen.showMessage("密码错误，请重新输入");
        }

        // 3. 处理用户操作（主菜单循环）
        while (true) {
            atmScreen.showMenu();
            String choice = scanner.nextLine();
            switch (choice) {
                case "1":
                    handleDeposit(); // 存款
                    break;
                case "2":
                    handleWithdraw(); // 取款
                    break;
                case "3":
                    handleTransfer(); // 转账
                    break;
                case "4":
                    handleQuery(); // 查询余额
                    break;
                case "5":
                    handleChangePwd(); // 更改密码
                    break;
                case "6":
                    atmScreen.showMessage("正在吐出银行卡，欢迎下次使用");
                    cardReader.ejectCard();
                    return;
                default:
                    atmScreen.showMessage("无效操作，请重新选择");
            }
        }
    }

    // 处理存款
    private void handleDeposit() {
        atmScreen.showMessage("请放入现金，输入存款金额：");
        double amount = Double.parseDouble(scanner.nextLine());
        if (currentAccount.deposit(amount)) {
            cashDispenser.updateStock(amount); // 更新出钞机库存
            atmScreen.showMessage("存款成功，当前余额：" + currentAccount.queryBalance());
            // 发送短信
            sendMessage(currentAccount.getPhone(),
                    "您的账户存入" + amount + "元，余额：" + currentAccount.queryBalance() + "元");
        } else {
            atmScreen.showMessage("存款失败（金额非法或账户异常）");
        }
    }

    // 处理取款
    private void handleWithdraw() {
        atmScreen.showMessage("请输入取款金额（100-5000元）：");
        double amount = Double.parseDouble(scanner.nextLine());
        if (currentAccount.withdraw(amount, cashDispenser)) {
            atmScreen.showMessage("取款成功，请取走现金");
            // 发送短信
            sendMessage(currentAccount.getPhone(),
                    "您的账户取出" + amount + "元，余额：" + currentAccount.queryBalance() + "元");
        } else {
            atmScreen.showMessage("取款失败（金额非法/余额不足/库存不足）");
        }
    }

    // 处理转账
    private void handleTransfer() {
        atmScreen.showMessage("请输入目标账户ID：");
        String targetId = scanner.nextLine();
        // 模拟获取目标账户
        Account targetAccount = getAccountById(targetId);
        if (targetAccount == null) {
            atmScreen.showMessage("目标账户不存在");
            return;
        }
        atmScreen.showMessage("请输入转账金额：");
        double amount = Double.parseDouble(scanner.nextLine());
        if (currentAccount.transfer(targetAccount, amount)) {
            atmScreen.showMessage("转账成功，当前余额：" + currentAccount.queryBalance());
            // 发送短信
            sendMessage(currentAccount.getPhone(),
                    "您向账户[" + targetId + "]转账" + amount + "元，余额：" + currentAccount.queryBalance() + "元");
        } else {
            atmScreen.showMessage("转账失败（金额非法/余额不足/账户异常）");
        }
    }

    // 处理查询余额
    private void handleQuery() {
        atmScreen.showMessage("当前账户余额：" + currentAccount.queryBalance() + "元");
    }

    // 处理更改密码
    private void handleChangePwd() {
        atmScreen.showMessage("请输入原密码：");
        String oldPwd = scanner.nextLine();
        atmScreen.showMessage("请输入新密码（至少6位）：");
        String newPwd = scanner.nextLine();
        if (currentAccount.changePassword(oldPwd, newPwd)) {
            atmScreen.showMessage("密码更改成功");
        } else {
            atmScreen.showMessage("密码更改失败（原密码错误或新密码非法）");
        }
    }

    // 模拟：通过卡号从银行系统获取账户
    private Account getAccountByCardNumber(String cardNumber) {
        // 张三的账户信息（示例数据）
        // 正常应该从数据库获取
        if ("6228481234567890123".equals(cardNumber)) {
            return new Account(
                    "A123456",
                    "6228481234567890123",
                    2000.0,    // 初始余额2000元
                    "123456",  // 密码（简化存储）
                    "13800138000", // 绑定手机号
                    Account.AccountStatus.NORMAL
            );
        }
        return null;
    }

    // 模拟：通过账户ID获取目标账户
    private Account getAccountById(String accountId) {
        // 李四的账户信息（示例数据）
        // 应从数据库获取
        if ("A654321".equals(accountId)) {
            return new Account(
                    "A654321",
                    "6228489876543210987",
                    1500.0,
                    "654321",
                    "13900139000",
                    Account.AccountStatus.NORMAL
            );
        }
        return null;
    }

    public boolean sendMessage(String phone, String content) {
        // 还可以加正则认证
        if (phone == null || phone.length() != 11) {
            System.out.println("手机号无效，短信发送失败");
            return false;
        }
        System.out.println("向[" + phone + "]发送短信：" + content);
        return true;
    }

    // 主方法：测试入口
    public static void main(String[] args) {
        new ATMController().start();
    }
}
