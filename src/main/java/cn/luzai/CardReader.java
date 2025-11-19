package cn.luzai;

import java.util.Scanner;

public class CardReader {
    // 读取银行卡
    public String readCard() {
        System.out.print("请输入银行卡号（模拟读取）：");
        return new Scanner(System.in).nextLine();
    }

    // 吐出银行卡
    public void ejectCard() {
        System.out.println("银行卡已吐出，请取走");
    }
}
