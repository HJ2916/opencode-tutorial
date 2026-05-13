# messy.py — 功能正常但代码混乱的成绩管理系统
# messy.py — Functionally correct but messy grade management system

# 全局变量 — 学生和成绩列表
# Global variables — student and grade lists
students = []
grades = []


def add():
    """添加学生和成绩（混在一起，没有分离关注点）"""
    """Add student and grade (mixed concerns, no separation)"""
    global students, grades
    name = input("Enter student name: ")
    grade = float(input("Enter grade: "))
    students.append(name)
    grades.append(grade)
    print(f"Added {name} with grade {grade}")


def show():
    """显示所有学生和成绩"""
    """Show all students and grades"""
    global students, grades
    if len(students) == 0:
        print("No students yet")
        return
    for i in range(len(students)):
        print(f"{i + 1}. {students[i]}: {grades[i]}")


def avg():
    """计算平均分"""
    """Calculate average grade"""
    global grades
    if len(grades) == 0:
        return 0
    total = 0
    for g in grades:
        total = total + g
    return total / len(grades)


def showavg():
    """显示平均分（函数名不规范）"""
    """Show average grade (non-standard naming)"""
    a = avg()
    print(f"Average grade: {a:.2f}")
    if a >= 60:
        print("Class average is passing!")
    else:
        print("Class average is failing!")


def main():
    """主菜单循环"""
    """Main menu loop"""
    while True:
        print("\n=== Grade Manager ===")
        print("1. Add student")
        print("2. Show all")
        print("3. Show average")
        print("4. Exit")
        choice = input("Choice: ")

        if choice == "1":
            add()
        elif choice == "2":
            show()
        elif choice == "3":
            showavg()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
