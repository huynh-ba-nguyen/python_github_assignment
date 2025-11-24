print("Welcome to my Python program!")

age = input("How old are you? ")

age = int(age)
years_until_hundred = 100 - age

try:
    age = int(age)
except ValueError:
    print("Please enter a valid number.")
    exit()

print(f"You have {years_until_hundred} years until you're 100 years old.")