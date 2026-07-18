import random
import string

print("=" * 50)
print("         PASSWORD GENERATOR")
print("=" * 50)

while True:
    try:
        length = int(input("\nEnter password length: "))

        if length <= 0:
            print("Password length must be greater than 0.")
            continue

        print("\nSelect character types:")

        upper = input("Include Uppercase Letters? (y/n): ").lower()
        lower = input("Include Lowercase Letters? (y/n): ").lower()
        numbers = input("Include Numbers? (y/n): ").lower()
        symbols = input("Include Special Characters? (y/n): ").lower()

        characters = ""

        if upper == "y":
            characters += string.ascii_uppercase

        if lower == "y":
            characters += string.ascii_lowercase

        if numbers == "y":
            characters += string.digits

        if symbols == "y":
            characters += string.punctuation

        if characters == "":
            print("\nPlease select at least one character type.")
            continue

        password = ""

        for i in range(length):
            password += random.choice(characters)

        print("\n" + "=" * 50)
        print("Generated Password:")
        print(password)
        print("=" * 50)

        again = input("\nGenerate another password? (y/n): ").lower()

        if again != "y":
            print("\nThank you for using Password Generator!")
            break

    except ValueError:
        print("Please enter a valid number.")