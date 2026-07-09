import numpy as np

names = []
scores = []


def show_menu():
    print()
    print("=" * 28)
    print("     成绩分析系统")
    print("=" * 28)
    print()
    print("1. 输入成绩数据")
    print("2. 查看成绩统计")
    print("3. 查看成绩排名")
    print("4. 查看成绩分布")
    print("5. 查询学生成绩")
    print("6. 退出系统")
    print()


def input_scores():
    global names, scores
    n = int(input("请输入学生人数："))
    names = []
    scores = []
    for i in range(n):
        name = input(f"请输入第{i+1}个学生姓名：")
        score = float(input("请输入成绩："))
        names.append(name)
        scores.append(score)
    print(f"已录入 {n} 名学生成绩")


def show_stats():
    if len(scores) == 0:
        print("暂无成绩数据，请先录入！")
        return
    arr = np.array(scores)
    print()
    print("--- 成绩统计 ---")
    print(f"总人数: {len(arr)}")
    print(f"平均分: {np.mean(arr):.2f}")
    print(f"最高分: {np.max(arr):.0f}")
    print(f"最低分: {np.min(arr):.0f}")
    print(f"标准差: {np.std(arr):.2f}")
    print(f"中位数: {np.median(arr):.1f}")
    print(f"及格率: {np.sum(arr >= 60) / len(arr) * 100:.1f}%")


def show_ranking():
    if len(scores) == 0:
        print("暂无成绩数据，请先录入！")
        return
    arr = np.array(scores)
    order = np.argsort(arr)[::-1]
    print()
    print("--- 成绩排名 ---")
    for rank, idx in enumerate(order, start=1):
        print(f"{rank}. {names[idx]}  {arr[idx]:.0f}分")


def show_distribution():
    if len(scores) == 0:
        print("暂无成绩数据，请先录入！")
        return
    arr = np.array(scores)
    a = np.sum(arr >= 90)
    b = np.sum((arr >= 80) & (arr < 90))
    c = np.sum((arr >= 70) & (arr < 80))
    d = np.sum((arr >= 60) & (arr < 70))
    f = np.sum(arr < 60)
    print()
    print("--- 成绩分布 ---")
    print(f"A (90-100): {a} 人")
    print(f"B (80-89):  {b} 人")
    print(f"C (70-79):  {c} 人")
    print(f"D (60-69):  {d} 人")
    print(f"F (<60):    {f} 人")


def query_score():
    if len(names) == 0:
        print("暂无成绩数据，请先录入！")
        return
    name = input("请输入要查询的学生姓名：")
    if name in names:
        idx = names.index(name)
        print(f"{name} 的成绩: {scores[idx]:.0f}分")
    else:
        print("未找到该学生！")


def main():
    while True:
        show_menu()
        choice = input("请选择：")
        if choice == "1":
            input_scores()
        elif choice == "2":
            show_stats()
        elif choice == "3":
            show_ranking()
        elif choice == "4":
            show_distribution()
        elif choice == "5":
            query_score()
        elif choice == "6":
            print("感谢使用，再见！")
            break
        else:
            print("输入有误，请重新选择！")


if __name__ == "__main__":
    main()
