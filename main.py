import random
import string


while True:
    print("""
        =================================
                Password Generator
        =================================

        """)

    print("This program will help you create a strong password.")
    print("You can choose the length of your password and the types of characters to include.")

    length = int(input("Enter password length: "))

    if length < 8:
        print("A strong password should be at least 8 characters long. Please try again.")

    else :
        num_special = input("Should the password contain number and special characters(Y/N)? ").upper()

        characters = string.ascii_letters

        if num_special == "Y":
            characters += string.digits + string.punctuation

            password = ""

            for i in range(length):
                    password += random.choice(characters)

            print("Your password is:", password)

        elif num_special == "N":
            password = ""

            for i in range(length):
                    password += random.choice(characters)

            print("Your password is:", password)

        else: 
            print("Invalid input. Please enter Y or N.")
