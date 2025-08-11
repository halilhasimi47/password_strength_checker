import re
import math

def load_common_passwords(file_path):
    with open(file_path, "r") as f:
        return {line.strip() for line in f}

def calculate_entropy(password):
    charset = 0
    if re.search(r'[a-z]', password):
        charset += 26
    if re.search(r'[A-Z]', password):
        charset += 26
    if re.search(r'[0-9]', password):
        charset += 10
    if re.search(r'[^a-zA-Z0-9]', password):
        charset += 32
    entropy = len(password) * math.log2(charset) if charset > 0 else 0
    return entropy

def check_password_strength(password, common_passwords):
    score = 0
    feedback = []

    if password in common_passwords:
        feedback.append("❌ Your password is too common!")
        return score, feedback

    if len(password) < 8:
        feedback.append("⚠️ Password is too short (minimum 8 characters recommended)")
    else:
        score += 1

    if re.search(r'[a-z]', password) and re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("⚠️ Use both lowercase and uppercase letters")

    if re.search(r'[0-9]', password):
        score += 1
    else:
        feedback.append("⚠️ Add at least one number")

    if re.search(r'[^a-zA-Z0-9]', password):
        score += 1
    else:
        feedback.append("⚠️ Add at least one special character (!@#...)")

    entropy = calculate_entropy(password)
    if entropy >= 60:
        score += 1
    else:
        feedback.append("⚠️ Password is predictable, make it more complex")

    return score, feedback

if __name__ == "__main__":
    common_passwords = load_common_passwords("common_passwords.txt")
    password = input("🔑 Enter your password: ")
    score, feedback = check_password_strength(password, common_passwords)

    print(f"\nSecurity Score: {score}/5")
    if score >= 4:
        print("✅ Your password is strong!")
    elif 2 <= score < 4:
        print("⚠️ Your password is medium strength, consider improving it.")
    else:
        print("❌ Your password is weak, change it immediately.")

    for f in feedback:
        print(f"- {f}")
