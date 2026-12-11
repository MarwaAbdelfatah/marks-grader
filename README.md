# Marks Grader

`grader.py` reads `marks.csv`, calculates each student's average, assigns a letter grade, and prints one result per student.

## CSV format

`marks.csv` must contain a `name` column and mark columns (`mark1`, `mark2`, `mark3`, `mark4`). Marks may be numeric values from 0 to 100; missing marks are ignored, and marks above 100 are capped at 100.

```csv
name,mark1,mark2,mark3,mark4
Sara,80,90,100,100
Omar,70,70,70,70
```

## Run

From this project directory:

```sh
python grader.py
```
