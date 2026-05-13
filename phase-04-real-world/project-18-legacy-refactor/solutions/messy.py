# The solution is a well-refactored version of messy.py.
# This is a reference — your AI's output may differ in details.
# 答案是一个重构好的版本的 messy.py。
# 这只是参考——AI 输出的具体细节可能不同。

from dataclasses import dataclass, field


@dataclass
class Student:
    """学生数据类 / Student data class"""
    name: str
    grade: float


class GradeManager:
    """成绩管理器 / Grade manager"""

    def __init__(self):
        self._students: list[Student] = []

    def add_student(self, name: str, grade: float) -> None:
        """添加学生 / Add a student"""
        self._students.append(Student(name, grade))
        print(f"Added {name} with grade {grade}")

    def show_all(self) -> None:
        """显示所有学生 / Show all students"""
        if not self._students:
            print("No students yet")
            return
        for i, s in enumerate(self._students, 1):
            print(f"{i}. {s.name}: {s.grade}")

    def average_grade(self) -> float:
        """计算平均分 / Calculate average grade"""
        if not self._students:
            return 0.0
        return sum(s.grade for s in self._students) / len(self._students)

    def show_average(self) -> None:
        """显示平均分及评价 / Show average and evaluation"""
        avg = self.average_grade()
        print(f"Average grade: {avg:.2f}")
        print("Class average is passing!" if avg >= 60 else "Class average is failing!")


def main():
    """主函数：菜单循环 / Main menu loop"""
    manager = GradeManager()
    menu = {
        "1": ("Add student", lambda: manager.add_student(
            input("Enter student name: "), float(input("Enter grade: ")))),
        "2": ("Show all", manager.show_all),
        "3": ("Show average", manager.show_average),
        "4": ("Exit", lambda: print("Goodbye!")),
    }

    while True:
        print("\n=== Grade Manager ===")
        for key, (desc, _) in menu.items():
            print(f"{key}. {desc}")
        choice = input("Choice: ")
        if choice in menu:
            if choice == "4":
                menu[choice][1]()
                break
            menu[choice][1]()
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
