# Simple calculator program
# Keeps running until the user decides to quit

while True:
    print("\n--- Simple Calculator ---")

    # Get the first number — keep asking if input is invalid
    while True:
        try:
            num1 = float(input("Enter the first number: "))
            break  # exit the loop if the number is valid
        except ValueError:
            print("That's not a valid number. Please try again.")

    # Get the second number — same approach
    while True:
        try:
            num2 = float(input("Enter the second number: "))
            break
        except ValueError:
            print("That's not a valid number. Please try again.")
    # TODO: get operation from user (Task 3)
    # TODO: show result (Task 4)

    # Ask if the user wants to go again
    again = input("Do you want to calculate again? (yes/no): ").strip().lower()
    if again == "no":
        print("Goodbye!")
        break
