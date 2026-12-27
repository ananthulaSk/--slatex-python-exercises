"""
Day 2 Assignment — E-Commerce Shopping Bill Calculator (SlateX @slatex_2026)

Goal:
  Practice Arithmetic, Comparison, Logical, and Assignment Operators.
  Production Standard: Uses `decimal.Decimal` for money calculations
  to avoid binary floating-point rounding bugs (e.g., 0.1 + 0.2 != 0.3).
"""

from decimal import Decimal, ROUND_HALF_UP

TWO_DP = Decimal("0.01")


def money(value: str | int | Decimal) -> Decimal:
    return Decimal(str(value)).quantize(TWO_DP, rounding=ROUND_HALF_UP)


def calculate_bill(
    subtotal: str | int | Decimal,
    discount_rate: str = "0.20",
    gst_rate: str = "0.18",
    free_delivery_threshold: str = "1500",
    is_prime: bool = False,
) -> dict:
    sub = money(subtotal)
    disc_amt = money(sub * Decimal(discount_rate))
    after_discount = money(sub - disc_amt)
    gst_amt = money(after_discount * Decimal(gst_rate))
    final_total = money(after_discount + gst_amt)

    # Comparison & Logical operators
    free_delivery = (final_total >= money(free_delivery_threshold)) or is_prime
    delivery_fee = money("0") if free_delivery else money("49")
    grand_total = money(final_total + delivery_fee)

    return {
        "subtotal": sub,
        "discount": disc_amt,
        "after_discount": after_discount,
        "gst": gst_amt,
        "free_delivery": free_delivery,
        "delivery_fee": delivery_fee,
        "grand_total": grand_total,
    }


if __name__ == "__main__":
    bill = calculate_bill(subtotal="2500", discount_rate="0.20", gst_rate="0.18", is_prime=False)
    print(f"Subtotal       : ₹{bill['subtotal']}")
    print(f"Discount (20%) : -₹{bill['discount']}")
    print(f"After Discount : ₹{bill['after_discount']}")
    print(f"GST (18%)      : +₹{bill['gst']}")
    print(f"Free Delivery  : {bill['free_delivery']} (Fee: ₹{bill['delivery_fee']})")
    print(f"Grand Total    : ₹{bill['grand_total']}")
    print("\n--- Why Decimal for Money? ---")
    print("float  : 0.1 + 0.2 == 0.3 ->", 0.1 + 0.2 == 0.3)
    print("Decimal: 0.1 + 0.2 == 0.3 ->", Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))
