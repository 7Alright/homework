import os

students = {}
subjects = ["语文", "数学", "英语"]


def input_scores():
    name = input("请输入学生姓名：").strip()
    if not name:
        print("姓名不能为空！")
        return
    student_id = input("请输入学号：").strip()
    if not student_id:
        print("学号不能为空！")
        return
    if student_id in students:
        print(f"学号 {student_id} 已存在，请勿重复录入！")
        return
    scores = {}
    print(f"请输入 {name} 的各科成绩：")
    for sub in subjects:
        while True:
            try:
                score = float(input(f"  {sub}："))
                if 0 <= score <= 100:
                    scores[sub] = score
                    break
                else:
                    print("成绩应在 0~100 之间，请重新输入！")
            except ValueError:
                print("输入无效，请输入数字！")
    students[student_id] = {"name": name, "scores": scores}
    print(f"学生 {name}（{student_id}）成绩录入成功！\n")


def query_student():
    student_id = input("请输入要查询的学号：").strip()
    if student_id in students:
        stu = students[student_id]
        print(f"\n姓名：{stu['name']}  学号：{student_id}")
        for sub in subjects:
            score = stu["scores"].get(sub, "未录入")
            print(f"  {sub}：{score}")
    else:
        print("未找到该学号的学生！")
    print()


def all_students():
    if not students:
        print("当前没有学生数据。\n")
        return
    eq = "="
    print(f"{'学号':<12}{'姓名':<8}{'语文':<8}{'数学':<8}{'英语':<8}")
    for sid, stu in students.items():
        scores = stu["scores"]
        print(f"{sid:<12}{stu['name']:<8}"
              f"{scores.get('语文', '-'):<8}"
              f"{scores.get('数学', '-'):<8}"
              f"{scores.get('英语', '-'):<8}")
    print()


def calc_statistics():
    if not students:
        print("没有学生数据，无法统计。\n")
        return
    print()
    for sub in subjects:
        sub_scores = [stu["scores"][sub] for stu in students.values() if sub in stu["scores"]]
        if sub_scores:
            avg = sum(sub_scores) / len(sub_scores)
            highest = max(sub_scores)
            lowest = min(sub_scores)
            print(f"{sub} - 平均分：{avg:.2f}，最高分：{highest:.1f}，最低分：{lowest:.1f}")
        else:
            print(f"{sub} 无数据")
    print()
    print("--- 个人平均分排名 ---")
    sorted_students = sorted(
        students.values(),
        key=lambda s: sum(s["scores"].values()) / len(s["scores"]),
        reverse=True
    )
    for i, stu in enumerate(sorted_students, 1):
        avg = sum(stu["scores"].values()) / len(stu["scores"])
        print(f"第 {i} 名：{stu['name']}  平均分：{avg:.2f}")
    print()


def menu():
    print("学生成绩管理系统")
    print("  1. 录入成绩")
    print("  2. 查询单个学生成绩")
    print("  3. 显示所有学生")
    print("  4. 统计（平均分/最高分/最低分）")
    print("  5. 退出系统")


def main():
    while True:
        menu()
        choice = input("请选择操作（1-5）：").strip()
        if choice == "1":
            input_scores()
        elif choice == "2":
            query_student()
        elif choice == "3":
            all_students()
        elif choice == "4":
            calc_statistics()
        elif choice == "5":
            print("感谢使用学生成绩管理系统，再见！")
            break
        else:
            print("输入无效，请输入 1~5 之间的数字！\n")

if __name__ == "__main__":
    main()