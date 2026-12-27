"""
Day 3 Assignment — Customer Registration Profile Generator (SlateX @slatex_2026)

Goal:
  Practice Strings, Indexing, Slicing, String Methods, input(), print(), and f-strings.
  Production Standard: Normalize & sanitize user input before storing or displaying.
"""


def build_profile(raw_name: str, raw_email: str, raw_phone: str) -> dict:
    clean_name = " ".join(raw_name.strip().split()).title()
    clean_email = raw_email.strip().lower()
    digits = "".join(ch for ch in raw_phone.strip() if ch.isdigit())
    if len(digits) < 10:
        raise ValueError("Phone number must contain at least 10 digits")
    masked_phone = f"{'*' * (len(digits) - 4)}{digits[-4:]}"
    return {
        "name": clean_name,
        "initials": "".join(part[0] for part in clean_name.split()),
        "email": clean_email,
        "masked_phone": masked_phone,
    }


if __name__ == "__main__":
    profile = build_profile(
        raw_name="  ananya   rao  ",
        raw_email="  Ananya.Rao@Gmail.COM ",
        raw_phone="+91 98765-43210",
    )
    print(f"Welcome, {profile['name']}! ({profile['initials']})")
    print(f"Email : {profile['email']}")
    print(f"Phone : {profile['masked_phone']}")
    print(f"Slice : 'SlateX'[::-1] -> {'SlateX'[::-1]}")
