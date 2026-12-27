# SlateX — Day 4: Conditional Statements (`if / elif / else`)

**Instagram:** `@slatex_2026` · **Tagline:** `LEARN · BUILD · DEPLOY`  
**Course Reference:** [Dave Ebbelaar — Complete Python Course for AI (`01:21:40`)](https://www.youtube.com/watch?v=ygXn5nV5qFc)

---

## Real-Life Problem
You try to withdraw **₹7,000** at an ATM, but your balance is **₹5,000**.  
How does the ATM decide whether to dispense cash or reject? **Conditional statements** — written cleanly in production with **guard clauses (early returns)** to avoid messy nested `if-else` blocks.

---

## Run Locally
```bash
python atm_sim.py
```

---

## Assignment
Extend `atm_sim.py` to:
1. Allow up to **3 PIN attempts** before locking the card.
2. Track `withdrawn_today` across multiple withdrawals.
3. Keep all amounts in `Decimal`.
4. Push your solution to GitHub!

---

## 3-Level Interview Prep
1. **Level 1 (Conceptual):** Difference between multiple independent `if` statements vs an `if-elif-else` chain?
2. **Level 2 (Output Prediction):** For `x = 15`, compare `if x > 10 / elif x > 5` vs `if x > 10 / if x > 5`.
3. **Level 3 (Engineering at Scale):** Two ATMs hit the same account at the exact same millisecond — what race condition occurs and how do databases prevent double-spending?
