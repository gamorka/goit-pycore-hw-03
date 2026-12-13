import re


def normalize_phone(phone_number: str) -> str:

    cleaned = re.sub(r"[^\d+]", "", phone_number)
    digits = cleaned.lstrip("+")

    if not digits:
        return ""

    if digits.startswith("380"):
        return "+" + digits

    if digits.startswith("38"):
        return "+" + digits

    return "+38" + digits