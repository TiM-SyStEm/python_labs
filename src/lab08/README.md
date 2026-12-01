# Лаборатораная работа №8
## Модель студента
```py
# Лаборатораная работа №8
## Модель студента
```py
from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")

def make_student(fio, birthdate, group, gpa):
    """
    Creates student record by fio, birthdate, groupm gpa.

    Input data
    ----------
    fio:
        Full name of student
    birthdate:
        Birthday
    group:
        Name of group
    gpa:
        GPA

    Returns
    -------
    Record of student-candidate.
    """
    student_candidate = {"fio": fio, "birthdate": birthdate, "group": group, "gpa": gpa}
    validate_student(student_candidate)
    return student_candidate

def validate_student(rec: dict) -> None:
    """
    Validates student record.

    Input data
    ----------
    rec: dict
        Input record.

    Returns
    -------
    None

    Raises
    ------
    ValueError: invalid format of student's data
    ValueError: invalid fio
    ValueError: invalid birthday date
    ValueError: invalid birthday date
    ValueError: invalid group
    ValueError: invalid GPA
    """
    fio, birthdate, group, gpa = rec.values()

    if set(rec) != set(STUDENT_FIELDS):
        raise ValueError("invalid format of student's data")

    if not isinstance(fio, str) or fio.strip() == "":
        raise ValueError("invalid fio")

    if not isinstance(birthdate, str):
        raise ValueError("invalid birthday date")  # noqa: TRY004

    try:
        dt = date.fromisoformat(birthdate)
        if dt > date.today():
            raise ValueError
    except ValueError:
        raise ValueError("invalid birthday date")

    if ( not isinstance(group, str) ) or group.strip() == "":
        raise ValueError("invalid group")

    if not ( isinstance(gpa, (float, int)) ) or ( not (0 <= gpa <= 5) ) or ( str(gpa) in ["True", "False"] ):
        raise ValueError("invalid GPA")

def student_age(rec: dict, today=None) -> int:
    """
    Returns age of student on date.

    Input data
    ----------
    rec: dict
        Validated record of student.
    today = None:
        Date in ISO-formatted string.

    Returns
    -------
    Age of student.
        int

    Raises
    ------
    ValueError: invalid birthdate.
    """

    if today is None:
        today = date.today()
    else:
        if not isinstance(today, str):
            raise ValueError("invalid birthdate")
        today = date.fromisoformat(today)

    dt = date.fromisoformat(rec["birthdate"])

    return today.year - dt.year - ( (today.month, today.day) <= (dt.month, dt.day) )

def format_student(rec: dict) -> str:
    """
    Return string about student.

    Input data
    ----------
    rec: dict
        Validated record of student.

    Returns
    -------
    Formated string.
    """
    fio_parts = rec["fio"].strip().split()
    iniz = f"{fio_parts[0]} {fio_parts[1][0]}. {fio_parts[2][0]}."
    return f"{iniz} ({rec["group"].strip()}), {student_age(rec)} лет, GPA {float(rec["gpa"])}"

def student_to_dict(rec: dict) -> dict:
    """
    Transforms student to dict.

    Input data
    ----------
    rec: dict
        Record of student.

    Returns
    -------
    Student as dict.

    Raises
    ------
    ValueError
    """
    validate_student(rec)
    return rec.copy()

def student_from_dict(d: dict) -> dict:
    """
    Gets student form dict.

    Input data
    ----------
    d: dict

    Returns
    -------
    Validated record of student.

    Raises
    ------
    ValueError
    """
    student: dict = {}

    for key in STUDENT_FIELDS:
        student.update({key: d[key]})

    validate_student(student)

    student["gpa"] = float(student["gpa"])

    return student

def update_student(rec, **fields) -> dict:
    """
    Updates student record.

    Input data
    ----------
    rec:
        Fields to update in student record.
    **fields

    Returns
    -------
    New record of student.
    """
    new_student = student_to_dict(rec)

    for key, value in fields.items():
        if key in STUDENT_FIELDS:
            new_student[key] = value
        else:
            raise ValueError("invalid key")

    return new_student
```

## Сереализация
```py
import json

from src.lab08.models import student_to_dict, validate_student


def students_to_json(students: list[dict], path: str):
    """
    Dumps list of students to JSON-file.

    Input data
    ----------
    students: list[dict]
    path: str
    """
    students = [student_to_dict(student) for student in students]

    with open(path, "w", encoding="utf-8") as f:
        json.dump(students, f, ensure_ascii=False, indent=2)

def students_from_json(path) -> list[dict]:
    """
    Loads students from JSON-files.
    Uses `strict` mode: first error -- end of work.

    Input data
    ----------
    path:
        Path to JSON-file.

    Returns
    -------
    List of validated students.
        list [dict]
    """
    with open(path, "r", encoding="utf-8") as f:
        students = json.load(f)

    right_students = []

    for i, student in enumerate(students):
        try:
            validate_student(student)
            right_students.append(student)
        except ValueError as ex:
            raise ValueError(f"[{i}] {ex}")

    return right_students
```

## Тесты
```py
import json

from src.lab08.models import student_to_dict, validate_student


def students_to_json(students: list[dict], path: str):
    """
    Dumps list of students to JSON-file.

    Input data
    ----------
    students: list[dict]
    path: str
    """
    students = [student_to_dict(student) for student in students]

    with open(path, "w", encoding="utf-8") as f:
        json.dump(students, f, ensure_ascii=False, indent=2)

def students_from_json(path) -> list[dict]:
    """
    Loads students from JSON-files.
    Uses `strict` mode: first error -- end of work.

    Input data
    ----------
    path:
        Path to JSON-file.

    Returns
    -------
    List of validated students.
        list [dict]
    """
    with open(path, "r", encoding="utf-8") as f:
        students = json.load(f)

    right_students = []

    for i, student in enumerate(students):
        try:
            validate_student(student)
            right_students.append(student)
        except ValueError as ex:
            raise ValueError(f"[{i}] {ex}")

    return right_students
```

Запустить тесты:
```
python -m src.lab08.test
```

| ![Скриншот №1](../../images/lab08/img01.png "Запуск проверки") |
| :--: |
| Рис 1. Запуск проверки |
