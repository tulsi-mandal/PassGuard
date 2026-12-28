import getpass
from pathlib import Path
def check_length(pw):
    """Return 0-3 points based on password length."""
    length = len(pw)
    if length >= 16:
        return 3
    elif length >= 12:
        return 2
    elif length >= 8:
        return 1
    else:
        return 0

def has_lowercase(pw):
    return any(c.islower() for c in pw)


def has_uppercase(pw):
    return any(c.isupper() for c in pw)


def has_digit(pw):
    return any(c.isdigit() for c in pw)


def has_symbol(pw):
    return any(not c.isalnum() for c in pw)

def load_common_passwords():
    path = Path(__file__).parent / "common_passwords.txt"
    return set(path.read_text().split())


def is_common(pw):
    common = load_common_passwords()
    lowered = pw.lower()
    core = lowered.rstrip("0123456789!@#$%^&*.?_-")
    core = core.translate(str.maketrans("@$013", "asoie"))
    return lowered in common or core in common


def has_pattern(pw):
    text = pw.lower()

    for i in range(len(text) - 2):
        if text[i] == text[i + 1] == text[i + 2]:
            return True

    sequences = ["abcdefghijklmnopqrstuvwxyz", "0123456789", "qwertyuiop"]
    for i in range(len(text) - 3):
        chunk = text[i:i + 4]
        if any(chunk in seq for seq in sequences):
            return True

    return False


def evaluate(pw):
    score = check_length(pw)
    tips = []

    if len(pw) < 12:
        tips.append("Use at least 12 characters")

    rules = [
        (has_lowercase, "Add at least one lowercase letter"),
        (has_uppercase, "Add at least one uppercase letter"),
        (has_digit, "Add at least one number"),
        (has_symbol, "Add at least one symbol"),
    ]

    for check, tip in rules:
        if check(pw):
            score += 1
        else:
            tips.append(tip)

    if len(pw) < 8 or score <= 3:
        rating = "Weak"
    elif score <= 5:
        rating = "Medium"
    else:
        rating = "Strong"

    if has_pattern(pw):
        tips.append("Avoid patterns like 1234, qwer or aaa")
        if rating == "Strong":
            rating = "Medium"

    if is_common(pw):
        score = 0
        rating = "Weak"
        tips.insert(0, "This is based on a very common password")

    return score, rating, tips


def main():
    pw = getpass.getpass("Enter a sample password: ")
    score, rating, tips = evaluate(pw)

    print(f"Score: {score}/7")
    print(f"Rating: {rating}")
    for tip in tips:
        print(f"- {tip}")


if __name__ == "__main__":
    main()