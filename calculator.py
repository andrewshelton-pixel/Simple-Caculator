# Simple calculator program
# Keeps running until the user decides to quit

while True:
    print("\n--- Simple Calculator ---")

    # TODO: get numbers from user (Task 2)
    # TODO: get operation from user (Task 3)
    # TODO: show result (Task 4)

    # Ask if the user wants to go again
    again = input("Do you want to calculate again? (yes/no): ").strip().lower()
    if again == "no":
        print("Goodbye!")
        break
