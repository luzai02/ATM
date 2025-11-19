package cn.luzai;

public class ATMScreen {
    // 显示消息
    public void showMessage(String message) {
        System.out.println("[ATM屏幕] " + message);
    }

    // 显示主菜单
    public void showMenu() {
        showMessage("\n===== ATM主菜单 =====");
        showMessage("1. 存款    2. 取款    3. 转账");
        showMessage("4. 查询余额    5. 更改密码    6. 退出");
        showMessage("请输入操作序号（1-6）：");
    }
}
