import getpass
import re

COMMON = {"password", "password123", "123456", "123456789", "qwerty", "letmein", "admin", "welcome"}

def analyze(password):
    checks = {
        "12+ characters": len(password) >= 12,
        "16+ characters": len(password) >= 16,
        "lowercase": bool(re.search(r"[a-z]", password)),
        "uppercase": bool(re.search(r"[A-Z]", password)),
        "number": bool(re.search(r"\d", password)),
        "symbol": bool(re.search(r"[^A-Za-z0-9]", password)),
    }
    score = sum(checks.values())
    feedback = []
    if len(password) < 12:
        feedback.append("Use at least 12 characters; longer is generally better.")
    if len(password) < 16:
        feedback.append("Consider a passphrase of 16 or more characters.")
    for name, passed in checks.items():
        if not passed and name not in {"12+ characters", "16+ characters"}:
            feedback.append("Consider adding: " + name)
    if password.lower() in COMMON:
        score = 0
        feedback.insert(0, "This is a commonly used password. Replace it.")
    if re.search(r"(.)\1{3,}", password):
        feedback.append("Avoid long runs of repeated characters.")
    if not feedback:
        feedback.append("Good basic characteristics. Use a unique password and MFA.")
    label = ("Very weak" if score < 2 else "Weak" if score < 3 else
             "Fair" if score < 4 else "Good" if score < 5 else "Strong")
    return score, label, feedback

def main():
    print("Password Guardian — local heuristic checker")
    print("Use a made-up test password, not a real account password.")
    password = getpass.getpass("Test password (hidden): ")
    score, label, feedback = analyze(password)
    print(f"Assessment: {label} ({score}/6)")
    for item in feedback:
        print("-", item)
    print("Input is not written to a file or sent over a network.")
    password = None

if __name__ == "__main__":
    main()
