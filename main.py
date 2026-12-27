"""One line: an alarm clock writes its owner's oversleeping excuse."""
import os

TEXT = (
    "As your alarm, I rang at 7:00, 7:09, and 7:18; he negotiated with "
    "all three, so please blame his snooze diplomacy, not my volume."
)


def validate(text):
    assert 0 < len(text) < 200, len(text)
    assert "\n" not in text
    lowered = text.lower()
    for keyword in ("alarm", "rang", "snooze", "7:00"):
        assert keyword in lowered, keyword


def main():
    validate(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
