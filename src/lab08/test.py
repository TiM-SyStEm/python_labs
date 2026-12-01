from typing_extensions import Callable

from src.lab08.models import format_student, make_student, student_age, student_from_dict, update_student
from src.lab08.serialize import students_from_json, students_to_json

print("Base tests:")
print("===========")
# ==== First test =====

student1 = make_student("Горлов Тимофей Дмитриевич", "2008-07-29", "БИВТ-26-6-1", 4.67)
student1_str = format_student(student1)
print(student1_str)
print(student_age(make_student("Горлов Тимофей Дмитриевич", "2008-12-01", "БИВТ-26-6-1", 4.67), today="2026-12-01"))


# =====================

# ==== Second test =====

student2 = make_student("Семенов Святослав Игоревич", "2008-06-04", "БИВТ-26-6-2", 3)
student2_str = format_student(student2)
print(student2_str)

# ======================

# ==== Third test =====

student3 = student_from_dict(
    {
        "fio": "Кто Ктот Ктотович",
        "birthdate": "2008-09-09",
        "group": "БИВТ-26-6-66",
        "gpa": 2.5,
        "sex": "male",
        "city": "Moscow"
    }
)
print(student3)
student_upd = update_student(student3, gpa=3)
print(student_upd)

# ======================

print("\nRaised errors:")
print("================")

def err_wrapper(exc: Callable, *args, **kwargs):
    try:
        exc(*args, **kwargs)
    except Exception as ex:  # noqa: BLE001
        print(f"{type(ex).__name__}: {ex}")

# ==== Fourth test =====

err_wrapper(make_student, "Горлов Тимофей Дмитриевич", "2008-29-29", "БИВТ-26-6-1", 4.67)
err_wrapper(make_student, "Горлов Тимофей Дмитриевич", "2008-07-29", "БИВТ-26-6-1", "4.67")
err_wrapper(update_student, student1, city="Moscow")

# ======================

# ==== Fifth test =====

students_to_json([student1, student2, student3], "data/lab08/students_output.json")
students_from_json("data/lab08/students_input.json")
err_wrapper(students_from_json, "data/lab08/students_bad.json")

# ======================
