#Welcome message
print("Welcome to my Python program!")

#Ask for user input
age = input("How old are you? ")

#Check if user input was valid data type
try:
    age = int(age)
except ValueError:
    print("Please enter a valid number.")
    exit()

#Perform calculation
years_until_hundred = 100 - age

#Response message
print(f"You have {years_until_hundred} years until you're 100 years old.")