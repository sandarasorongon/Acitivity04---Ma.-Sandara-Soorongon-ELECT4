class EmptyListError(Exception):
    pass


numbers = []

while True:
    try:
        n = int(input("Enter number of elements: "))
        if n <= 0:
            print("Please enter a number greater than 0.")
            continue
        break
    except ValueError:
        print("Invalid input! Please enter an integer.")

i = 1
while i <= n:
    try:
        val = float(input(f"Enter number {i}: "))
        numbers.append(val)
        i += 1
    except ValueError:
        print("Invalid input! Please enter a numeric value.")

while True:
    print("\n----------------------------------------")
    print("Number List:")
    print(numbers)
    print("----------------------------------------")

    print("Choose an action:")
    print("1 - Calculate sum and average")
    print("2 - Divide two numbers")
    print("3 - Access element by index")
    print("4 - Add a new number")

    try:
        choice = int(input("Enter your choice: "))

        if not numbers:
            raise EmptyListError("The list is empty!")

        if choice == 1:
            total = sum(numbers)
            avg = total / len(numbers)
            print("Sum:", total)
            print("Average:", avg)

        elif choice == 2:
            i1 = int(input("Enter index of numerator: "))
            i2 = int(input("Enter index of denominator: "))
            result = numbers[i1] / numbers[i2]
            print("Result:", result)

        elif choice == 3:
            idx = int(input("Enter index to access: "))
            print("Value:", numbers[idx])

        elif choice == 4:
            new_num = float(input("Enter new number: "))
            numbers.append(new_num)
            print("Number added successfully!")

        else:
            print("Invalid choice!")

    except ValueError:
        print("Error: Invalid input!")
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed!")
    except IndexError:
        print("Error: Index out of range!")
    except EmptyListError as e:
        print("Error:", e)
    finally:
        print("\n----------------------------------------")

    cont = input("Do you want to continue? (yes/no): ").lower()
    if cont != "yes":
        print("\nProgram terminated!")
        break
