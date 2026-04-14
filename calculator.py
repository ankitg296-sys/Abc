def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def main():
    print("Simple Calculator (Addition & Subtraction)")
    print("-------------------------------------------")

    while True:
        print("\nChoose an operation:")
        print("  1. Addition (+)")
        print("  2. Subtraction (-)")
        print("  3. Quit")

        choice = input("\nEnter choice (1/2/3): ").strip()

        if choice == "3":
            print("Goodbye!")
            break

        if choice not in ("1", "2"):
            print("Invalid choice. Please enter 1, 2, or 3.")
            continue

        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        if choice == "1":
            result = add(a, b)
            print(f"{a} + {b} = {result}")
        else:
            result = subtract(a, b)
            print(f"{a} - {b} = {result}")


if __name__ == "__main__":
    main()
