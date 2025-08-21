# Author : Gabriel Francisco
# Email  : gabrielsantinifrancisco@outlook.com

# Description:
# This script generates a random password of length 30 using uppercase letters, lowercase letters, digits, and special characters.
# When run directly, it prints the generated password to the console.

##########################
# INITIAL SETUP
##########################
import random
import string

##########################
# FUNCTIONS
##########################

def generate_password() -> str:
    """
    Generates a random password of length 30 containing a mix of uppercase letters, lowercase letters, digits, and special characters.

    The password is constructed as follows:
    - 4 uppercase letters (each can appear at most 3 times)
    - 4 lowercase letters (each can appear at most 3 times)
    - 4 digits
    - 4 special characters from the set "~!@*=-+_" (each can appear at most 3 times)
    - The remaining characters (to reach a total length of 30) are randomly chosen from all character sets

    The resulting password is shuffled to ensure randomness.

    Returns:
        str: The generated password.
    """
    upper_chars = string.ascii_uppercase
    lower_chars = string.ascii_lowercase
    digits = string.digits
    special_chars = "~!@*=-+_"

    password = []
    used_upper = []
    used_lower = []
    used_special = []

    for _ in range(4):
        char = random.choice(upper_chars)
        while used_upper.count(char) >= 3: char = random.choice(upper_chars)
        password.append(char)
        used_upper.append(char)

    for _ in range(4):
        char = random.choice(lower_chars)
        while used_lower.count(char) >= 3: char = random.choice(lower_chars)
        password.append(char)
        used_lower.append(char)

    for _ in range(4):
        char = random.choice(digits)
        password.append(char)

    for _ in range(4):
        char = random.choice(special_chars)
        while used_special.count(char) >= 3: char = random.choice(special_chars)
        password.append(char)
        used_special.append(char)

    random.shuffle(password)

    remaining_length = 30 - len(password)
    for _ in range(remaining_length):
        char = random.choice(upper_chars + lower_chars + digits + special_chars)
        password.append(char)

    random.shuffle(password)
    password_str = ''.join(password)
    return password_str


##########################
# DEFAULT EXECUTION
##########################
print("Random Password:", generate_password())
