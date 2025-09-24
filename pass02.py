import secrets
import string

def generate_password_with_name(name, length=12, use_upper=True, use_digits=True, use_symbols=True):
    # Start with lowercase letters
    chars = string.ascii_lowercase

    if use_upper:
        chars += string.ascii_uppercase
    if use_digits:
        chars += string.digits
    if use_symbols:
        chars += "!@#$%^&*()_+=-[]{}/"

    if length < len(name):
        raise ValueError("Password length must be at least as long as your name.")

    # Fill the rest of the password with random characters
    remaining_length = length - len(name)
    random_part = ''.join(secrets.choice(chars) for _ in range(remaining_length))

    # Mix the name into the random characters (shuffle for randomness)
    combined = list(name + random_part)
    secrets.SystemRandom().shuffle(combined)

    return ''.join(combined)


if __name__ == "__main__":
    name = input("Enter your name: ")
    length = int(input("Enter password length: "))
    password = generate_password_with_name(name, length)
    print("Your secure password is:", password)
