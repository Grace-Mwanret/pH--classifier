user_input = int(input("Enter a pH value (0 to 14): "))
if user_input >= 0 and user_input < 7:
    print("Substance is acidic.")
elif user_input == 7:
    print("Substance is neutral.")
elif user_input > 7 and user_input <= 14:
    print("Substance is alkaline.")
else:
    print("Invalid input")
