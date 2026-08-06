import re

def has_min_length(password):
    """Returns True if the password has 8 or more characters."""
    return len(password) >= 8

def has_digit(password):
    """Returns True if the password contains at least one number."""
    return any(char.isdigit() for char in password)

def has_special_char(password):
    """Returns True if the password contains a special character."""
    # Matches common special characters like @, #, $, etc.
    return bool(re.search(r'[@#$%.!^&*(),.?":{}|<>]', password))

if __name__ == "__main__":
    test_str = "vitvellore"
    print(f"Testing password: '{test_str}'")
    print(f"Has minimum length (>=8): {has_min_length(test_str)}")
    print(f"Has digit: {has_digit(test_str)}")
    print(f"Has special character: {has_special_char(test_str)}")
