# Goal: show how input works, type conversion, and basic math output.


print("Welcome! We'll do some math.\n")

# Get two numbers from the user and ask for their name to personalize the experience
name = input("what's your name?")
print (f"Hi,{name}! Lets go do some math.\n")

Birthday = input("What's is your birthday?")
Favoirte_food = input("What's is your favorite food?")
number1 = int(input("Enter a number:"))
number2 = int(input("Enter another number:"))

print(f"Your birthday is {Birthday} and your favoirte food is {Favoirte_food}")
print(f"The numbers you entered are {number1} and {number2}.")
print(number1 + number2)
print(f"The sum of {number1} and {number2} is {number1 + number2}.")




# Student  notes (say out loud):

        # “input() is always text. That’s why we convert.”

        # “float() lets us do decimal math; int() is only whole numbers.”

        # “Division by zero crashes programs—so we check first.”

        # “{value:.2f} rounds to 2 decimals right in the f-string.”

# Common pitfalls to point out:

        # Forgetting to cast → "3" + "4" becomes "34" (string concatenation)

        # Using ^ for exponent (Python uses **)

        # Missing quotes around string literals

        # Forgetting the f in f-strings