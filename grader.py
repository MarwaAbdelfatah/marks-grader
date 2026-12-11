import csv
from pathlib import Path


def calculate_average(marks):
    valid_marks = []

    for mark in marks:
        if mark is None:
            continue

        text = str(mark).strip()
        if not text:
            continue

        try:
            value = float(text)
        except ValueError:
            continue

        valid_marks.append(min(value, 100))

    if not valid_marks:
        return 0.0

    return round(sum(valid_marks) / len(valid_marks), 2)


def letter_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def read_students(csv_path):
    with csv_path.open("r", newline="", encoding="utf-8-sig") as csv_file:
        reader = csv.DictReader(csv_file)
        if not reader.fieldnames:
            return []

        fieldnames = [field.strip() for field in reader.fieldnames]
        normalized_names = {field.lower(): field for field in fieldnames}
        name_field = normalized_names.get("name")
        if name_field is None:
            name_field = fieldnames[0]

        mark_fields = [
            field
            for field in fieldnames
            if field != name_field
            and field.lower() not in {"student_id", "id"}
        ]

        students = []
        for row in reader:
            name = (row.get(name_field) or "").strip()
            if not name:
                continue
            marks = [row.get(field) for field in mark_fields]
            students.append((name, marks))

        return students


def main():
    csv_path = Path(__file__).resolve().with_name("marks.csv")

    try:
        students = read_students(csv_path)
    except FileNotFoundError:
        print("No data found")
        return

    if not students:
        print("No data found")
        return

    for name, marks in students:
        average = calculate_average(marks)
        print(f"{name} | Average: {average} | Grade: {letter_grade(average)}")


if __name__ == "__main__":
    main()
