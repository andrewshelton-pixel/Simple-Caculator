# Simple calculator program
# Keeps running until the user decides to quit

running = True
while running:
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

    # Ask the user which operation to perform
    while True:
        operation = input("Choose operation — add or subtract: ").strip().lower()
        if operation in ("add", "subtract"):
            break  # valid choice, exit the loop
        else:
            print("Please type 'add' or 'subtract'.")

    # Perform the calculation
    if operation == "add":
        result = num1 + num2
        symbol = "+"
    else:
        result = num1 - num2
        symbol = "-"

    # Display the result
    # Show as a whole number if there's no decimal part (e.g. 3 not 3.0)
    def fmt(n):
        return int(n) if n == int(n) else n

    print(f"Result: {fmt(num1)} {symbol} {fmt(num2)} = {fmt(result)}")

    # Ask if the user wants to go again — keep asking until they say yes or no
    while True:
        again = input("Do you want to calculate again? (yes/no): ").strip().lower()
        if again == "no":
            print("Goodbye!")
            running = False  # tells the outer loop to stop
            break
        elif again == "yes":
            break
        else:
            print("Please type 'yes' or 'no'.")
