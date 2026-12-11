# SPEC: Student Marks Grader

## Goal
A Python script that reads student marks from a CSV file and prints
each student's average and letter grade.

## Input
File: marks.csv 
Columns: name,mark1,mark2,mark3, mark4 
Each mark is a number from 0 to 100.

## Output
One line per student:
Sara | Average: 90.0 | Grade: A
Average is rounded to 2 decimal places.

## Grade bands
A: 90 and above | B: 80 and above | C: 70 and above
D: 60 and above | F: below 60

## Edge cases
1. Empty file: print "No data found" and exit.
2. Missing mark: average only the marks that exist.
3. Mark above 100: cap it at 100.

## Checks
1. Sara,80,90,100 -> 90.0, A
2. Omar,70,70,70 -> 70.0, C (exactly on the boundary)
3. Lina,60,,80 -> 70.0, C (missing mark ignored)
4. Adam,120,80,100 -> 93.3, A (120 capped to 100)
5. Empty file -> prints "No data found"