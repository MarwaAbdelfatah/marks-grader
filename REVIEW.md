# REVIEW

I tested the generated grader.py by adding a few invalid rows to a copy of marks.csv and comparing the output with my own calculations. SPEC.md does not say what should happen in these cases, so the agent made its own choices without telling me.

## Problem 1: Negative mark is accepted silently
- **What it is:** I changed Ahmed Hassan's quiz mark to -92. The script accepted it and included it in the average. It printed 45.25 and grade F, with no warning.
- **Why it matters:** If the minus sign was a typing mistake, the real average is 91.25 (grade A). A wrong input silently changes a student's grade.
- **How I checked:** I edited the CSV, ran `python grader.py`, and calculated (-92 + 88 + 95 + 90) / 4 = 45.25 by hand. The output matched, so the script really used the negative value.

## Problem 2: A letter instead of a number is ignored silently
- **What it is:** I replaced Mona Ali's quiz mark with the letter B. The script skipped it without any message and averaged the other three marks (79.0, grade C).
- **Why it matters:** A typing mistake is treated like a missing mark, so the student is graded as if the mark never existed, and nobody is told.
- **How I checked:** I edited the CSV, ran the script, and calculated (82 + 75 + 80) / 3 = 79.0. The output matched, which confirms the letter was dropped.

## Problem 3: A student with no marks gets 0 and grade F
- **What it is:** I added a row with all four marks empty. The script printed average 0 and grade F instead of reporting missing data.
- **Why it matters:** A student who did not take the exams, or whose data is lost, looks like a student who failed. This is an assumption the agent made on its own.
- **How I checked:** I added `S012,Test Four,,,,` to the CSV and ran the script. I saw the 0 and F in the output.

## Conclusion
In all three cases the code did not crash, but it made silent decisions. A good fix would be to print a warning for invalid or missing marks, and to skip students who have no marks at all. After testing, I restored marks.csv to the original data.