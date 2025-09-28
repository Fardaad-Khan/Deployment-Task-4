def calculator():
    print("=== Docker CLI Calculator ===")
    while True:
        print("\nChoose an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")
        
        choice = input("Enter choice (1/2/3/4/5): ").strip()
        
        if choice == "5":
            print("Goodbye! Thanks for using the Docker Calculator")
            break
        
        if choice not in {"1", "2", "3", "4"}:
            print("❌ Invalid choice, please try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("❌ Invalid input. Please enter numbers only.")
            continue

        if choice == "1":
            result = num1 + num2
            operation = "+"
        elif choice == "2":
            result = num1 - num2
            operation = "-"
        elif choice == "3":
            result = num1 * num2
            operation = "*"
        elif choice == "4":
            if num2 == 0:
                print("⚠️ Error: Division by zero is not allowed.")
                continue
            result = num1 / num2
            operation = "/"

        print(f"Result: {num1} {operation} {num2} = {result:.2f}")


if __name__ == "__main__":
    calculator()
