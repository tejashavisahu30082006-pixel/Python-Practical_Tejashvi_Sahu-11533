import calculator as c

print("===== SCIENTIFIC CALCULATOR =====")

while True:
    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Trigonometry")
    print("9. Show History")
    print("10. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 10:
            print("Calculator Closed")
            break

        if choice == 9:
            print("\nCalculation History:")
            for item in c.history:
                print(item)
            continue

        if choice in [1, 2, 3, 4, 5]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                result = c.arithmetic(a, b, "+")
            elif choice == 2:
                result = c.arithmetic(a, b, "-")
            elif choice == 3:
                result = c.arithmetic(a, b, "*")
            elif choice == 4:
                result = c.arithmetic(a, b, "/")
            else:
                result = c.power(a, b)

            operation = f"{a}, {b} = {result}"

        elif choice == 6:
            a = float(input("Enter number: "))
            result = c.square_root(a)
            operation = f"Square root of {a} = {result}"

        elif choice == 7:
            a = float(input("Enter number: "))
            result = c.logarithm(a)
            operation = f"Log of {a} = {result}"

        elif choice == 8:
            a = float(input("Enter angle in degrees: "))
            op = input("Enter sin/cos/tan: ").lower()
            result = c.trigonometry(a, op)
            operation = f"{op}({a}) = {result}"

        else:
            raise ValueError("Invalid menu choice")

        print("Result:", result)

    except ValueError as e:
        print("Value Error:", e)

    except ZeroDivisionError:
        print("Error: Cannot divide by zero")

    except OverflowError:
        print("Error: Calculation result is too large")

    except c.NegativeSqrtError as e:
        print("Custom Error:", e)

    else:
        c.history.append(operation)
        print("Calculation saved successfully!")

    finally:
        print("AUDIT STATUS: Calculation attempt completed.")