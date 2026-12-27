# SlateX — Day 1: Variables & Data Types

**Instagram:** `@slatex_2026` · **Tagline:** `LEARN · BUILD · DEPLOY`  
**Course Reference:** [Dave Ebbelaar — Complete Python Course for AI (`51:45`)](https://www.youtube.com/watch?v=ygXn5nV5qFc)

---

## Real-Life Problem
Imagine you are building a banking app. A customer has **₹10,000** in their account and deposits **₹2,000**.  
Where does your application store that information? **Variables** — and Python chooses the right **data type** (`int`, `float`, `str`, `bool`) for each piece of data.

---

## Run Locally
```bash
python bank_tracker.py
```

---

## Assignment
Modify `bank_tracker.py` to:
1. Take `customer_name`, `initial_balance`, and `deposit_input` using `input()`.
2. Convert string inputs to `float` / `int` safely.
3. Add a withdrawal variable and print the final balance.
4. Push your code to GitHub with a short README explaining what you learned!

---

## 3-Level Interview Prep (From Day 1)
1. **Level 1 (Conceptual):** What is a variable in Python? What are the 4 basic data types?
2. **Level 2 (Output Prediction):** If `balance = "10000"` and `deposit = 2000`, what happens on `balance + deposit`? How do you fix it?
3. **Level 3 (Engineering at Scale):** How would you manage **10,000 customer balances**? Why do plain variables fail in production banking systems? *(Think: databases, transactions, validation, concurrency.)*
