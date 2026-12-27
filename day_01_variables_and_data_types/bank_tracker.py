"""
Day 1 Assignment — Bank Account Balance Tracker (SlateX @slatex_2026)

Goal:
  Practice Variables, Data Types (int, float, str, bool), and Type Conversion.
"""


def run_tracker(customer_name: str, age: int, initial_balance: float, deposit_input: str, is_active: bool = True) -> dict:
    # Convert string input (like from input()) into float before math
    deposit_amount = float(deposit_input)
    if deposit_amount <= 0:
        raise ValueError("Deposit amount must be positive")
    updated_balance = initial_balance + deposit_amount
    return {
        "customer_name": customer_name,
        "age": age,
        "is_active": is_active,
        "initial_balance": initial_balance,
        "deposit": deposit_amount,
        "updated_balance": updated_balance,
    }


if __name__ == "__main__":
    result = run_tracker(
        customer_name="Rahul",
        age=25,
        initial_balance=10000.50,
        deposit_input="2000",
        is_active=True,
    )
    print(f"Account Holder : {result['customer_name']} (Age: {result['age']})")
    print(f"Active Status  : {result['is_active']}")
    print(f"Previous Bal   : ₹{result['initial_balance']:.2f}")
    print(f"Deposit        : ₹{result['deposit']:.2f}")
    print(f"Updated Bal    : ₹{result['updated_balance']:.2f}")
