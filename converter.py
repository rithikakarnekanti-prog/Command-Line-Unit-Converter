
# Command-Line Unit Converter


# 1. Length Conversion: Kilometres to Miles
def km_to_miles(km):
    return km * 0.621371


# 2. Weight Conversion: Kilograms to Pounds
def kg_to_pounds(kg):
    return kg * 2.20462


# 3. Temperature Conversion: Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# 4. Input Validation Function
def get_number(message):
    while True:
        try:
            value = input(message).strip()

            if value == "":
                print("Input cannot be empty. Try again.")
                continue

            return float(value)

        except ValueError:
            print("That is not a number. Try again.")


# 5. Main Menu
def main():

    while True:

        print("\n===== UNIT CONVERTER =====")
        print("1. Kilometres to Miles")
        print("2. Kilograms to Pounds")
        print("3. Celsius to Fahrenheit")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            km = get_number("Enter distance in kilometres: ")
            result = km_to_miles(km)
            print(f"{km:.2f} km = {result:.2f} miles")

        elif choice == "2":
            kg = get_number("Enter weight in kilograms: ")
            result = kg_to_pounds(kg)
            print(f"{kg:.2f} kg = {result:.2f} pounds")

        elif choice == "3":
            celsius = get_number("Enter temperature in Celsius: ")
            result = celsius_to_fahrenheit(celsius)
            print(f"{celsius:.2f} °C = {result:.2f} °F")

        elif choice == "0":
            print("Thank you for using Unit Converter!")
            break

        else:
            print("Invalid option. Please choose 0, 1, 2 or 3.")


# Start the program
if __name__ == "__main__":
    main()
