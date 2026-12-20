MIN_LENGTH = 8


def is_strong_password(password):
    """Accept a password with at least MIN_LENGTH characters
    that contains at least one letter and one digit."""
    if len(password) <= MIN_LENGTH:
        return False
    has_digit = any(c.isdigit() for c in password)
    has_letter = any(c.isalpha() for c in password)
    return has_digit and has_letter


def can_login(username, password, users):
    """`users` maps a username to its password. True only on an exact match."""
    return users.get(username) == password
