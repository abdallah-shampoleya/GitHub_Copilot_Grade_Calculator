# Grade Calculator

This is a small Python project that reads student names and scores from a CSV file, assigns a letter grade, and shows a summary in the terminal.

## Project Files

- `grade_calculator.py` – the final Python program.
- `grade_calculator_original.py` – the first version generated with Copilot.
- `students.csv` – the input file used when running the program.
- `test_data/` – CSV files used to test different cases.
- `copilot_prompts.txt` – the prompts used with GitHub Copilot.
- `Grade_Calculator_Report.docx` – the project specification, code review, and test results.

## How to Run

1. Make sure Python is installed.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Run the program:

   `python grade_calculator.py`

The program reads `students.csv` from the project folder by default.

## Testing with the CSV Files

The files inside `test_data` are separate test cases. They are kept in that folder so the original `students.csv` stays unchanged.

To run one of these tests:

1. Open the test CSV file you want to use.
2. Copy its contents.
3. Paste the contents into `students.csv`, replacing the existing data.
4. Save the file and run the program again.

After testing, restore the original data in `students.csv`.

## Grading System

- 90–100: A
- 80–89: B
- 70–79: C
- 60–69: D
- Below 60: F

Scores from 0 to 100 are accepted, including decimal scores.
