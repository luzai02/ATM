package cn.luzai;

/**
 * @author 陆载
 * @description 出钞机类
 */
public class CashDispenser {
    private double cashStock;       // 当前现金库存
    private final double maxWithdraw = 5000.0; // 单次最大取款额
    private final double minWithdraw = 100.0;  // 单次最小取款额

    // 构造方法（初始库存10万元）
    public CashDispenser() {
        this.cashStock = 100000.0;
    }

    // 检查库存是否充足
    public boolean checkStock(double amount) {
        return amount <= this.cashStock && amount >= minWithdraw && amount <= maxWithdraw;
    }

    // 出钞（成功则扣减库存）
    public boolean dispenseCash(double amount) {
        if (checkStock(amount)) {
            this.cashStock -= amount;
            return true;
        }
        return false;
    }

    // 更新库存（存款时增加）
    public void updateStock(double amount) {
        if (amount > 0) {
            this.cashStock += amount;
        }
    }

    // Getter方法
    public double getCashStock() { return cashStock; }
    public double getMaxWithdraw() { return maxWithdraw; }
    public double getMinWithdraw() { return minWithdraw; }
}
