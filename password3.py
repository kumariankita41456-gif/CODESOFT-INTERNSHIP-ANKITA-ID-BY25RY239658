import random
import string

def generate_password(length):
    # characters to choose from
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # generate password
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# user input
length = int(input("Enter password length: "))

# generate and display password
generated_password = generate_password(length)
print("Generated Password:", generated_password)
