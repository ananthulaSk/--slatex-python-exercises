"""
Day 5 Assignment — Bank Transaction History Processor (SlateX @slatex_2026)

Goal:
  Practice for loops, while loops, range(), break, and continue.
  Production Standard: Uses `decimal.Decimal` for all money totals.
"""

from decimal import Decimal


def process_transactions(transactions: list[str], opening_balance: str = "0.00") -> dict:
    balance = Decimal(opening_balance)
    total_deposits = Decimal("0.00")
    total_withdrawals = Decimal("0.00")
    largest_deposit = Decimal("0.00")
    stopped_early = False

    for raw in transactions:
        amt = Decimal(raw)
        if amt == Decimal("0"):
            continue  # Skip zero-value entries
        if amt > Decimal("0"):
            total_deposits += amt
            if amt > largest_deposit:
                largest_deposit = amt
            balance += amt
        else:
            withdrawal = abs(amt)
            if balance - withdrawal < Decimal("0"):
                stopped_early = True
                break  # Stop before overdrawing the account
            total_withdrawals += withdrawal
            balance -= withdrawal

    return {
        "total_deposits": total_deposits,
        "total_withdrawals": total_withdrawals,
        "closing_balance": balance,
        "largest_deposit": largest_deposit,
        "stopped_early": stopped_early,
    }


if __name__ == "__main__":
    sample = ["5000", "-1200", "0", "3000", "-800", "-9000"]
    summary = process_transactions(sample)
    print(f"Total Deposits    : ₹{summary['total_deposits']:.2f}")
    print(f"Total Withdrawals : ₹{summary['total_withdrawals']:.2f}")
    print(f"Largest Deposit   : ₹{summary['largest_deposit']:.2f}")
    print(f"Closing Balance   : ₹{summary['closing_balance']:.2f}")
    print(f"Stopped Early?    : {summary['stopped_early']}")
