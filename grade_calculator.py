import csv


def get_letter_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


total_records = 0
valid_students = 0
invalid_students = 0

try:
    with open("students.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            # Ignore rows where every field is empty.
            if not row or all(
                value is None or not str(value).strip()
                for value in row.values()
            ):
                continue

            total_records += 1
            name = (row.get("student_name") or "").strip()

            if not name:
                print("Skipping record: student name is missing.")
                invalid_students += 1
                continue

            score_text = (row.get("score") or "").strip()

            if not score_text:
                print(f"Skipping {name}: score is missing.")
                invalid_students += 1
                continue

            try:
                score = float(score_text)
            except ValueError:
                print(f"Skipping {name}: score must be a number.")
                invalid_students += 1
                continue

            if not 0 <= score <= 100:
                print(f"Skipping {name}: score must be between 0 and 100.")
                invalid_students += 1
                continue

            letter_grade = get_letter_grade(score)
            print(f"{name}: {score:g} - Grade {letter_grade}")
            valid_students += 1

    if total_records == 0:
        print("No student records found.")

    print("\nSummary")
    print(f"Total student records: {total_records}")
    print(f"Valid students: {valid_students}")
    print(f"Invalid students: {invalid_students}")

except FileNotFoundError:
    print("Error: students.csv was not found. Keep it in the same folder as this program.")