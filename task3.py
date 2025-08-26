import random
import string

print("---- Password Generator ----")

try:
    length = int(input("Enter desired password length: "))

    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    all_characters = letters + digits + symbols

    password = ''.join(random.choice(all_characters) for _ in range(length))

    print("Your generated password is:", password)

except ValueError:
    print("Please enter a valid number for length.")