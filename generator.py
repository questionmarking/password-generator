"""Cryptographically secure password generator."""

import secrets
import string


def generate_password(length=16, use_digits=True,
                      use_symbols=True, use_uppercase=True):
    """Generate a random password using the `secrets` module."""
    if length < 4:
        raise ValueError("Length must be at least 4 characters.")

    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase if use_uppercase else ""
    digits = string.digits if use_digits else ""
    symbols = "!@#$%^&*()-_=+[]{}|;:,.<>?" if use_symbols else ""

    all_chars = lowercase + uppercase + digits + symbols

    # Guarantee at least one char of each requested type
    password = [secrets.choice(lowercase)]
    if uppercase:
        password.append(secrets.choice(uppercase))
    if digits:
        password.append(secrets.choice(digits))
    if symbols:
        password.append(secrets.choice(symbols))

    while len(password) < length:
        password.append(secrets.choice(all_chars))

    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def rate_strength(password):
    """Simple strength rating."""
    score = 0
    if len(password) >= 12:
        score += 1
    if len(password) >= 16:
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1

    if score <= 3:
        return "Weak", "red"
    elif score <= 4:
        return "Medium", "yellow"
    elif score <= 5:
        return "Strong", "green"
    else:
        return "Very strong", "bright_green"