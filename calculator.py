print("=" * 50)
print("      PYTHON MATHEMATICAL CALCULATOR")
print("=" * 50)

while True:

    print("\nMENU")
    print("+   Addition")
    print("-   Subtraction")
    print("*   Multiplication")
    print("/   Division")
    print("\\   Floor Division")
    print("^   Power")
    print("%   Modulus")
    print("C   Clear Screen")
    print("OFF Exit")

    symbol = input("\nChoose an operator: ").upper()

    match symbol:

        case "OFF":
            print("\nExiting Calculator...")
            break

        case "C":
            print("\nScreen Cleared Successfully.")

        case "+" | "-" | "*" | "/" | "\\" | "^" | "%":

            first_value = float(input("Enter Number 1: "))
            second_value = float(input("Enter Number 2: "))

            match symbol:

                case "+":
                    outcome = first_value + second_value

                case "-":
                    outcome = first_value - second_value

                case "*":
                    outcome = first_value * second_value

                case "/":
                    if second_value == 0:
                        print("Error! Zero is not allowed.")
                        continue
                    outcome = first_value / second_value

                case "\\":
                    if second_value == 0:
                        print("Error! Zero is not allowed.")
                        continue
                    outcome = first_value // second_value

                case "^":
                    outcome = first_value ** second_value

                case "%":
                    if second_value == 0:
                        print("Error! Zero is not allowed.")
                        continue
                    outcome = first_value % second_value

            print("\n========================")
            print("Computed Answer:", outcome)
            print("========================")

        case _:
            print("\nInvalid Operator!")