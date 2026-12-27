# SlateX — Day 5: Loops (`for` & `while`)

**Instagram:** `@slatex_2026` · **Tagline:** `LEARN · BUILD · DEPLOY`  
**Course Reference:** [Dave Ebbelaar — Complete Python Course for AI (`01:44:09`)](https://www.youtube.com/watch?v=ygXn5nV5qFc)

---

## Real-Life Problem
A customer's monthly bank statement has **500 transactions**. Developers don't write 500 lines of code — they use **loops** (`for` / `while`) with `continue` (skip entries) and `break` (stop safely on overdraft).

---

## Run Locally
```bash
python txn_processor.py
```

---

## Assignment
Extend `txn_processor.py` to:
1. Count how many deposits and how many withdrawals were processed.
2. Add a `while` loop retry menu (max 3 attempts) for entering the opening balance.
3. Keep all currency math in `Decimal`.
4. Push your solution to GitHub!

---

## 3-Level Interview Prep
1. **Level 1 (Conceptual):** Difference between `for` and `while` loops? When can an infinite loop occur?
2. **Level 2 (Output Prediction):** Given `[1, 2, 3, 4]`, compare output when hitting `3` with `continue` vs `break`.
3. **Level 3 (Engineering at Scale):** Why does a naive Python `for` loop struggle on 10 million bank transactions? What alternatives do production systems use? *(SQL aggregation, batching, streaming.)*
