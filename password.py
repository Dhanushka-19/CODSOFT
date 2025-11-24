import random
import string

print("🔐 Welcome to the Password Generator!\n")
password_length = int(input("Enter the desired password length: "))

letters = string.ascii_letters       
numbers = string.digits              
symbols = string.punctuation
all_characters = letters + numbers + symbols
password = "".join(random.choice(all_characters) for _ in range(password_length))
print("\nYour generated password is:")
print("➡️ ", password)
print("\nKeep it safe! 😊")
