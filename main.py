"""A 2030 forecast, delivered by the kitchen of the future."""

FORECAST = [
    "By 2030 your fridge will judge your midnight snacks,",
    "auto-order salad,",
    "and still let the ice maker win every argument about noise.",
]


MAX_CHARS = 180


def validate(text):
    assert 0 < len(text) <= MAX_CHARS, len(text)
    assert text.startswith("By 2030") and text.endswith(".")
    assert "\n" not in text and "  " not in text, "one clean line only"
    assert text.count(".") == 1, "forecast must be a single sentence"
    for keyword in ("fridge", "salad", "ice maker"):
        assert keyword in text, keyword
    return text


if __name__ == "__main__":
    print(validate(" ".join(FORECAST)))
