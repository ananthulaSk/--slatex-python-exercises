# SlateX — Day 2: Operators & Expressions

**Instagram:** `@slatex_2026` · **Tagline:** `LEARN · BUILD · DEPLOY`  
**Course Reference:** [Dave Ebbelaar — Complete Python Course for AI (`51:45`)](https://www.youtube.com/watch?v=ygXn5nV5qFc)

---

## Real-Life Problem
You place an order worth **₹2,500** on an e-commerce app with a **20% discount**, **18% GST**, and **free delivery** on orders `>= ₹1,500` (or Prime members).  
How does the app compute every rupee accurately and decide free delivery? **Operators** — paired with **`decimal.Decimal`** in production so money math never suffers binary floating-point rounding bugs.

---

## Run Locally
```bash
python billing_calc.py
```

---

## Assignment
Extend `billing_calc.py` to:
1. Accept `subtotal`, `coupon_code` (e.g., `"SAVE10"` for 10% off), and `is_prime` (`y/n`) from `input()`.
2. Keep **all** currency math in `Decimal` (never `float`).
3. Use `+=` / `-=` assignment operators to update the running bill step by step.
4. Push your solution to GitHub with a clear README!

---

## 3-Level Interview Prep (From Day 1)
1. **Level 1 (Conceptual):** What is the difference between `=` and `==`, and between `and` and `or`?
2. **Level 2 (Output Prediction):** Predict the output of `True and False or True`, and `10 // 3` vs `10 / 3`.
3. **Level 3 (Engineering at Scale):** Why is `0.1 + 0.2 == 0.3` `False` in Python? How do fintech & billing systems avoid rounding bugs? *(Answer: `decimal.Decimal` or storing integer paise/cents.)*
