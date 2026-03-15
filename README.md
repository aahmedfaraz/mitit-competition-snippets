# Competitive Programming Local Tester

A simple local testing setup to quickly verify your solution against sample test cases during programming contests.

## Files in this folder

```
compare.py
sol.py
sample_input.txt
sample_output.txt
my_answer.txt
README.md
```

### `compare.py`

Main script that:

* Runs `sol.py`
* Feeds input from `sample_input.txt`
* Saves your program output to `my_answer.txt`
* Compares it with `sample_output.txt`
* Shows differences if outputs do not match
* Displays execution time

### `sol.py`

Your solution for the problem.

Write your competitive programming code here.

### `sample_input.txt`

Paste the **sample input from the problem statement** here.

### `sample_output.txt`

Paste the **expected sample output from the problem statement** here.

### `my_answer.txt`

Automatically generated file.

This contains the **output produced by your solution** when `compare.py` runs.

You do **not** edit this file manually.

---

# How to Use During a Contest

When you read a problem (for example in MIT or any programming contest):

### Step 1 — Add sample input

Paste the problem's sample input into:

```
sample_input.txt
```

### Step 2 — Add expected output

Paste the sample output into:

```
sample_output.txt
```

### Step 3 — Write your solution

Implement the solution inside:

```
sol.py
```

### Step 4 — Run the tester

Run:

```
python compare.py
```

You **do NOT need to run `sol.py` directly**.

`compare.py` will automatically:

1. Execute `sol.py`
2. Feed the input
3. Generate `my_answer.txt`
4. Compare the result with `sample_output.txt`
5. Show whether the outputs match

---

# Output Behavior

If correct:

```
✔ Output matches expected output
```

If wrong:

* The script shows the **first mismatched line**
* Displays **expected vs actual output**
* Shows a **diff view** to help debugging

---

# Typical Workflow

```
Read problem
↓
Paste sample input/output
↓
Write solution in sol.py
↓
Run: python compare.py
↓
Fix mistakes if output differs
```

---

This setup helps you **debug faster during contests** and avoid manual testing.
