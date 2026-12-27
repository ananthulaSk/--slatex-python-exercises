# SlateX — Day 3: Strings & Input/Output

**Instagram:** `@slatex_2026` · **Tagline:** `LEARN · BUILD · DEPLOY`  
**Course Reference:** [Dave Ebbelaar — Complete Python Course for AI (`58:17`)](https://www.youtube.com/watch?v=ygXn5nV5qFc)

---

## Real-Life Problem
A user types `"  ananya   rao  "` and `"  Ananya.Rao@Gmail.COM "` into a registration form.  
How does your app turn messy raw input into a clean `"Welcome, Ananya Rao!"` profile card and mask their phone number safely? **Strings, String Methods, Slicing, and f-strings!**

---

## Run Locally
```bash
python customer_profile.py
```

---

## Assignment
Modify `customer_profile.py` to:
1. Read `raw_name`, `raw_email`, and `raw_phone` using `input()`.
2. Validate that the email contains `"@"` and `"."`.
3. Display the cleaned profile card using f-strings.
4. Push your solution to GitHub!

---

## 3-Level Interview Prep
1. **Level 1 (Conceptual):** Why are strings **immutable** in Python?
2. **Level 2 (Output Prediction):** What does `'SlateX'[::-1]` output? What type does `input('Age: ')` return?
3. **Level 3 (Engineering at Scale):** How do you normalize and sanitize user-submitted emails and names before storing them in a production database?
