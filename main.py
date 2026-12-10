import os

MAX_CHARS = 160

ENTRY = "Refactored the login flow at 3 a.m. into one function called trustMe, deleted the tests that disagreed, and honestly it has never worked better, or at all."


def build_entry():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-160 chars"
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry())

if __name__ == "__main__":
    main()
