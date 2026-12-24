# Python Data Types – Operations Practical (VS Code)

This practical is for degree students who have completed Python basics and data types.
You will run small programs and observe the operations supported by each data type.

## 1. What you need
- Python 3 installed
- Visual Studio Code
- VS Code Python extension (Microsoft)

## 2. Open the project
1. Download and extract `python_data_types_operations.zip`.
2. Open VS Code.
3. Select **File → Open Folder**.
4. Choose the extracted folder `python_data_types_operations`.
5. Open the `01_numeric_operations.py` file.

## 3. Run a Python file
- Open a file in the editor.
- Click the ▶ Run Python File button in the top-right, or
- Open **Terminal → New Terminal** and run:

```bash
python 01_numeric_operations.py
```

On some Windows systems, use:

```bash
py 01_numeric_operations.py
```

Run each file separately, in order from 01 to 10. Read the comments and compare the output.

## 4. Practical sequence
| File | Topic | Main operations |
|---|---|---|
| 01 | Numeric types | arithmetic, comparison, floor division, modulus, power |
| 02 | Strings | indexing, slicing, concatenation, repetition, methods |
| 03 | Boolean | logical operations, comparisons, truth values |
| 04 | Lists | access, update, add, remove, sort, reverse |
| 05 | Tuples | access, slicing, count, index, unpacking |
| 06 | Range | create ranges, access, membership, convert to list |
| 07 | Sets | add, update, remove, union, intersection, difference |
| 08 | Dictionaries | access, add, update, delete, keys, values, items |
| 09 | Frozensets | immutable set, membership, union, intersection |
| 10 | Type conversion | convert between common types and inspect types |

## 5. Suggested teaching flow
1. Explain the purpose of the data type.
2. Ask students to predict the output before running the code.
3. Run the program and discuss the output.
4. Change the sample values and run it again.
5. Give students the practice tasks at the bottom of each file.

## 6. Important notes
- `input()` returns a string. Convert it with `int()` or `float()` when needed.
- Lists are mutable (changeable); tuples and strings are immutable (cannot be changed in place).
- Sets store unique values and do not guarantee display order.
- Dictionary keys are unique.
- `remove()` raises an error if the item is missing; `discard()` on a set does not.
- A one-item tuple needs a comma: `(10,)`.
- `range(1, 6)` generates 1, 2, 3, 4, 5; the stop value is excluded.

## 7. Practice challenge
Create a student record using a dictionary. Store the student's name, age, percentage and subjects.
Then:
- Add one more subject to the subjects list.
- Calculate the average of three marks.
- Check whether the average is at least 40.
- Print the student's name and all subjects.
- Store unique subject names in a set.


This is branch Nitin 