import random
import string

print("Welcome to the Password Generator!")
n = int(input("Enter the length of the password: "))
c = string.ascii_letters + string.digits + string.punctuation
password = ''.join(random.choice(c) 
    for _ in range(n))
print("Generated Password:", password)
print("Keep it safe!")

