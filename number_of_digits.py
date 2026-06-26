# Take input from the user
user_input = input("Enter a number: ")

# Convert to integer to strip leading zeros, then take absolute value
try:
    number = abs(int(user_input))
    # Count the characters in the string representation
    digit_count = len(str(number))
    print(f"Total digits: {digit_count}")
except ValueError:
    print("Please enter a valid integer.")
