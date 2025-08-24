import random
import string

def generate_password(length):
    # Characters: letters, digits, and symbols
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# User input
length = int(input("Enter the desired length of the password: "))

# Generate and display password
password = generate_password(length)
print("Generated Password:", password)
