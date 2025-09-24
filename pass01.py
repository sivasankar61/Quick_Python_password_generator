import secrets
import string

def generate_password(length=12, use_upper=True, use_digits=True, use_symbols=True):
    # Start with lowercase letters
    chars = string.ascii_lowercase

    if use_upper:
        chars += string.ascii_uppercase
    if use_digits:
        chars += string.digits
    if use_symbols:
        chars += "!@#$%^&*()_+=-[]{}/"

    if not chars:
        raise ValueError("No character sets selected!")

    # Generate password securely
    return ''.join(secrets.choice(chars) for _ in range(length))


if __name__ == "__main__":
    length = int(input("Enter password length: "))
    password = generate_password(length)
    print("Your secure password is:", password)
