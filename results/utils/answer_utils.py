import re
from decimal import Decimal
from fractions import Fraction


def normalize_answer(value):
    if value is None:
        return None

    text = str(value).strip()
    text = text.replace("−", "-")
    text = re.sub(r"\s+", "", text)
    text = text.replace(",", ".")

    # Fractions
    if re.fullmatch(r"[+-]?\d+/\d+", text):
        try:
            fraction = Fraction(text)

            if fraction.denominator == 1:
                return str(fraction.numerator)

            return f"{fraction.numerator}/{fraction.denominator}"

        except (ValueError, ZeroDivisionError):
            return None

    # Integers and decimals
    if re.fullmatch(r"[+-]?\d+(?:\.\d+)?", text):
        number = Decimal(text)
        result = format(number, "f")

        if "." in result:
            result = result.rstrip("0").rstrip(".")

        return "0" if number == 0 else result

    return None


def extract_answer(response):
    if not isinstance(response, str):
        return None

    text = response.strip()

    # Direct numeric response
    direct = normalize_answer(text)
    if direct is not None:
        return direct

    # Remove Markdown formatting
    text = text.replace("**", "").replace("`", "")

    # Find explicit final answer
    matches = re.findall(
        r"(?:Відповідь|Answer)\s*:\s*([^\n]+)",
        text,
        flags=re.IGNORECASE
    )

    if matches:
        candidate = matches[-1].strip().rstrip(".")
        return normalize_answer(candidate)

    return None

