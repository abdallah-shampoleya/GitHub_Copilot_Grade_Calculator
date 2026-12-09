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


try:
    with open("students.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row["student_name"].strip()

            try:
                score = int(row["score"])
            except (ValueError, TypeError):
                print(f"Skipping {name}: score must be a whole number.")
                continue

            if score < 0 or score > 100:
                print(f"Skipping {name}: score must be between 0 and 100.")
                continue

            letter_grade = get_letter_grade(score)
            print(f"{name}: {score} — Grade {letter_grade}")

except FileNotFoundError:
    print("Error: students.csv was not found. Keep it in the same folder as this program.")