import secrets
import string


def generate_password(length):
    """Generate a password containing all four character categories."""
    if length < 4:
        raise ValueError("Password length must be at least 4.")

    # Pick at least one character from each required category.
    password_chars = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(string.punctuation),
    ]

    # Fill the remaining positions from all available character categories.
    all_characters = (
        string.ascii_lowercase
        + string.ascii_uppercase
        + string.digits
        + string.punctuation
    )

    for _ in range(length - 4):
        password_chars.append(secrets.choice(all_characters))

    # Securely shuffle the characters so the required categories are not
    # always in the first four positions.
    secrets.SystemRandom().shuffle(password_chars)

    return "".join(password_chars)


def main():
    print("=== Python Password Generator ===")

    while True:
        try:
            length = int(input("Enter password length (minimum 4): "))

            if length < 4:
                print("Please enter a length of at least 4.")
                continue

            password = generate_password(length)
            print("\nYour generated password:", password)
            print("Password length:", len(password))
            print("Contains lowercase, uppercase, digits and symbols.")

            again = input("\nGenerate another password? (y/n): ").strip().lower()
            if again != "y":
                print("Thank you for using the Password Generator!")
                break

        except ValueError:
            print("Invalid input. Please enter a whole number.")


if __name__ == "__main__":
    main()
