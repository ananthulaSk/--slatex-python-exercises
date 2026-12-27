"""
Day 4 Assignment — ATM Withdrawal Simulator (SlateX @slatex_2026)

Goal:
  Practice if / elif / else, logical operators, and clean guard clauses (early returns).
  Production Standard: Uses `decimal.Decimal` for account balance & withdrawal amounts.
"""

from decimal import Decimal

CORRECT_PIN = "4321"
DAILY_LIMIT = Decimal("20000.00")


def withdraw(balance: Decimal, pin: str, amount_str: str, withdrawn_today: Decimal = Decimal("0.00")) -> tuple[bool, Decimal, str]:
    # Guard clauses (flat, readable production style)
    if pin != CORRECT_PIN:
        return False, balance, "Rejected: Invalid PIN"

    amount = Decimal(amount_str)
    if amount <= Decimal("0"):
        return False, balance, "Rejected: Amount must be positive"
    if amount % Decimal("100") != Decimal("0"):
        return False, balance, "Rejected: Enter amount in multiples of ₹100"
    if withdrawn_today + amount > DAILY_LIMIT:
        return False, balance, "Rejected: Daily limit (₹20,000) exceeded"
    if amount > balance:
        return False, balance, "Rejected: Insufficient balance"

    new_balance = balance - amount
    return True, new_balance, f"Approved: ₹{amount:.2f} dispensed | New balance: ₹{new_balance:.2f}"


if __name__ == "__main__":
    bal = Decimal("5000.00")
    for test_pin, test_amt in [("1111", "1000"), ("4321", "7000"), ("4321", "250"), ("4321", "2000")]:
        ok, bal, msg = withdraw(bal, test_pin, test_amt)
        print(f"PIN={test_pin} AMT=₹{test_amt:>4s} -> {msg}")
