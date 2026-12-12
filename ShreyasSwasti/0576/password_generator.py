
import string
import secrets


def generate_password(length=12):
    if length < 8:
        raise ValueError("Password length must be at least 8")

    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special = string.punctuation

    characters = lowercase + uppercase + digits + special

    password = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(digits),
        secrets.choice(special)
    ]

    password += [
        secrets.choice(characters)
        for _ in range(length - 4)
    ]

    secrets.SystemRandom().shuffle(password)

    return ''.join(password)


if __name__ == "__main__":
    length = int(input("Enter password length: "))
    print("Generated password:", generate_password(length))
