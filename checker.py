COMMON = {"password", "123456", "qwerty", "admin", "welcome"}

def check(password):
    tips = []
    if password.lower() in COMMON:
        return "Weak", ["This is a very common password."]
    if len(password) < 12:
        tips.append("Use at least 12 characters.")
    if not any(c.isupper() for c in password):
        tips.append("Add a capital letter.")
    if not any(c.islower() for c in password):
        tips.append("Add a small letter.")
    if not any(c.isdigit() for c in password):
        tips.append("Add a number.")
    if all(c.isalnum() for c in password):
        tips.append("Add a symbol.")

    rating = "Strong" if not tips else "Medium" if len(tips) <= 2 else "Weak"
    return rating, tips

rating, tips = check(input("Test password (not a real one): "))
print("Strength:", rating)
for tip in tips:
    print("-", tip)
