"""Regular expressions / Düzenli ifadeler."""
import re

if __name__ == "__main__":
    print(re.findall(r"\d+", "Order 42 contains 3 items"))
    print(bool(re.fullmatch(r"[A-Z]{2}\d{3}", "AB123")))
