# program.py

def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Take input from user
number = int(input("Enter a number: "))

result = check_even_odd(number)

print(f"The number {number} is {result}")