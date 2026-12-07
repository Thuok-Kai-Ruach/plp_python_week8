
# PERSONAL MINI-TOOLKIT - WEEK 8 FINAL PROJECT

# Tool 1: Simple Calculator
# This tool performs basic mathematical calculations.
def calculator():
    print("\n--- Simple Calculator ---")

    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")

        operation = input("Choose an operation (1-4): ")

        if operation == "1":
            result = num1 + num2
        elif operation == "2":
            result = num1 - num2
        elif operation == "3":
            result = num1 * num2
        elif operation == "4":
            if num2 == 0:
                print("Sorry, division by zero is not allowed.")
                return
            result = num1 / num2
        else:
            print("Invalid operation. Please try again.")
            return

        print(f"The answer is: {result}")

    except ValueError:
        print("Please enter valid numbers.")


# Tool 2: To-Do List
# This tool allows users to add, view and remove tasks.
def todo_list():
    tasks = []

    while True:
        print("\n--- To-Do List ---")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Return to main menu")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            task = input("Enter your task: ")
            if task.strip():
                tasks.append(task)
                print(f"Task '{task}' added successfully!")
            else:
                print("Task cannot be empty.")

        elif choice == "2":
            if len(tasks) == 0:
                print("Your to-do list is empty.")
            else:
                print("\nYour Tasks:")
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

        elif choice == "3":
            if len(tasks) == 0:
                print("There are no tasks to remove.")
            else:
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

                try:
                    task_number = int(input("Enter task number to remove: "))

                    if 1 <= task_number <= len(tasks):
                        removed = tasks.pop(task_number - 1)
                        print(f"Task '{removed}' removed successfully!")
                    else:
                        print("Invalid task number.")

                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "4":
            print("Returning to the main menu...")
            break

        else:
            print("Invalid choice. Please select 1-4.")


# Tool 3: Number Checker
# This tool checks whether a number is positive, negative or zero.
def number_checker():
    print("\n--- Number Checker ---")

    try:
        number = float(input("Enter a number: "))

        if number > 0:
            print(f"{number} is a positive number.")
        elif number < 0:
            print(f"{number} is a negative number.")
        else:
            print("The number is zero.")

    except ValueError:
        print("Please enter a valid number.")


# Main program: Displays the menu and runs the selected tool.
def main():
    print("Welcome to My Personal Mini-Toolkit!")

    while True:
        print("\n===== PERSONAL MINI-TOOLKIT =====")
        print("1. Simple Calculator")
        print("2. To-Do List")
        print("3. Number Checker")
        print("4. Quit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            calculator()

        elif choice == "2":
            todo_list()

        elif choice == "3":
            number_checker()

        elif choice == "4":
            print("Thank you for using my Mini-Toolkit. Goodbye!")
            break

        else:
            print(f"Sorry, '{choice}' is not a valid choice. Please select 1-4.")


# Start the program.
if __name__ == "__main__":
    main()
