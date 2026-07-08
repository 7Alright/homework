import math
import os

HISTORY_FILE = "calc_history.txt"

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("除数不能为 0！")
    return a / b


def power(a, b):
    return a ** b


def sqrt_calc(a):
    if a < 0:
        raise ValueError("不能对负数开平方！")
    return math.sqrt(a)


def save_history(record):
    """将一条计算记录追加到历史文件"""
    try:
        with open(HISTORY_FILE, "a", encoding="utf-8") as f:
            f.write(record + "\n")
    except IOError as e:
        print(f"保存历史记录失败：{e}")


def read_history():
    """从历史文件读取所有计算记录"""
    if not os.path.exists(HISTORY_FILE):
        print("暂无历史记录。\n")
        return
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            records = f.readlines()
        if records:
            print("\n" + "=" * 40)
            print("         计算历史记录")
            print("=" * 40)
            for i, record in enumerate(records, 1):
                print(f"{i:>3}. {record.strip()}")
            print()
        else:
            print("暂无历史记录。\n")
    except IOError as e:
        print(f"读取历史记录失败：{e}")


def clear_history():
    """清空历史记录"""
    try:
        if os.path.exists(HISTORY_FILE):
            os.remove(HISTORY_FILE)
            print("历史记录已清空！\n")
        else:
            print("暂无历史记录可清空。\n")
    except IOError as e:
        print(f"清空历史记录失败：{e}")


def get_number(prompt):
    """获取用户输入的数字，带异常处理"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("输入无效，请输入数字！")


def run_binary_op(name, symbol, func):
    """执行二元运算并记录历史"""
    print(f"\n--- {name} ---")
    a = get_number("请输入第一个数：")
    b = get_number("请输入第二个数：")
    try:
        result = func(a, b)
        record = f"{a} {symbol} {b} = {result}"
        print(f"结果：{record}")
        save_history(record)
    except (ZeroDivisionError, ValueError) as e:
        print(f"错误：{e}")
    print()


def run_unary_op(name, symbol, func):
    """执行一元运算并记录历史"""
    print(f"\n--- {name} ---")
    a = get_number(f"请输入要{symbol}的数：")
    try:
        result = func(a)
        record = f"{symbol}({a}) = {result}"
        print(f"结果：{record}")
        save_history(record)
    except ValueError as e:
        print(f"错误：{e}")
    print()


def show_menu():
    print(" 数学计算器")
    print("  1. 加法（+）")
    print("  2. 减法（-）")
    print("  3. 乘法（×）")
    print("  4. 除法（÷）")
    print("  5. 幂运算（^）")
    print("  6. 开平方（√）")
    print("  7. 查看历史记录")
    print("  8. 清空历史记录")
    print("  9. 退出")


def main():
    
    while True:
        show_menu()
        choice = input("请选择操作（1-9）：").strip()

        if choice == "1":
            run_binary_op("加法", "+", add)
        elif choice == "2":
            run_binary_op("减法", "-", subtract)
        elif choice == "3":
            run_binary_op("乘法", "\u00d7", multiply)
        elif choice == "4":
            run_binary_op("除法", "\u00f7", divide)
        elif choice == "5":
            run_binary_op("幂运算", "^", power)
        elif choice == "6":
            run_unary_op("开平方", "\u221a", sqrt_calc)
        elif choice == "7":
            read_history()
        elif choice == "8":
            clear_history()
        elif choice == "9":
            print("感谢使用数学计算器，再见！")
        else:
            print("输入无效，请输入 1~9 之间的数字！\n")

if __name__ == "__main__":
    main()