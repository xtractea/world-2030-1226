"""A 2030 forecast, delivered by the kitchen of the future."""

FORECAST = [
    "By 2030 your fridge will judge your midnight snacks,",
    "auto-order salad,",
    "and still let the ice maker win every argument about noise.",
]


def validate(text):
    assert len(text) <= 180, len(text)
    assert text.startswith("By 2030")
    assert "fridge" in text
    return text


if __name__ == "__main__":
    print(validate(" ".join(FORECAST)))
