
def check_password(password):

    score = 0

    if len(password) >= 12:
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(not char.isalnum() for char in password):
        score += 1

    print("\n--- PASSWORD SECURITY REPORT ---")

    if score <= 2:
        print("Strength: Weak")
    elif score <= 4:
        print("Strength: Moderate")
    else:
        print("Strength: Strong")

    print("Security checks passed:", score, "/ 5")


password = input("Enter a password to check: ")
check_password(password)
