import time
import os

# Main extra features of these programs are listed below:

# Inventory Check Program:
# EXTRA!!! When there is a surplus of milk, tells user the how many days left the milk
# has in the fridge based on the pasteurization date of the
# milk received (milk is considered safe for 21 days after pasteurization)


# Transaction Calculator Program:
# EXTRA!!! Displays an order summary for the customer, so they can clearly see what they are paying for.

# EXTRA!!! Displays whether the customer is owed change.

# EXTRA!!! Made a function handles the customer's request for a receipt and prints one if they ask for it.
# Part of receipt code reprompts user for valid input (if they do not enter Y or N for the receipt option).

# EXTRA!!!
# User Experience Features:
# Time.sleep() functions are used to create a better user experience by giving the user time to read the output
# and understand what is happening in the program. Time.sleep() is also used to create a more realistic user experience.


# General Functions and "Helper Functions" (Menu, Clear Screen, Restart)

def main_menu():
    clear_screen()
    print("1. Inventory Check")
    print("2. Transaction Calculator")
    print("3. Exit")
    return input("Make a selection (Choose a number from the menu): ")


def match_case(menu_option):
    match menu_option:
        case "1":
            inventory_check()
        case "2":
            order_option = order_menu()
            global global_order_option
            global_order_option = order_option
            while order_option != "1" and order_option != "2":
                print("Error")
                time.sleep(2)
                print("Reloading order menu...")
                time.sleep(2)
                order_option = order_menu()
            # End While Loop
            transaction_calculator()
        case "3":
            print("Goodbye")
            time.sleep(5)
            clear_screen()


def restart_and_clear_screen():
    time.sleep(2)
    print("Restaring inventory check...")
    time.sleep(3)
    os.system("cls" if os.name == "nt" else "clear")


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


# Program 1 START - Inventory Check

def inventory_check():
    clear_screen()
    milk_gallons = input(
        "How many gallons of milk are currently in the fridge? ")
    lattes = input("How many lattes are expected to be sold today? ")

    try:
        milk_gallons = float(milk_gallons)

    except ValueError:
        print("Invalid input for milk gallons.")
        restart_and_clear_screen()
        return inventory_check()
    # invalid input testing

    try:
        lattes = int(lattes)
    except ValueError:
        print("Invalid input for lattes.")
        restart_and_clear_screen()
        return inventory_check()
    # invalid input testing

    latte_milk_ratio = lattes * 0.1
    milk_equation = milk_gallons - latte_milk_ratio

    if milk_equation == 0:
        print("Exact - You have the perfect amount of milk to meet the demand for lattes today.")

    elif milk_equation > 0:
        days_old = input(
            "How many days ago was the shipment of milk pasteurized? ")

    try:
        days_old = int(days_old)
    except ValueError:
        print("Invalid input for days old. Enter a whole number.")
        restart_and_clear_screen()
        return inventory_check()
    # invalid input testing

        days_left = 21 - days_old
        print("Surplus")
        print(f"{milk_equation} excess gallons of milk")
        print(f"{days_left} days left before the shipment of milk expires")

    # EXTRA!!! When there is a surplus of milk, tells user the how many days left the milk
    # has in the fridge based on the pasteurization date of the
    # milk received (milk is considered safe for 21 days after pasteurization)

    else:
        milk_equation = abs(milk_equation)
        print("Shortage")
        print(f"{milk_equation} gallons of milk needed")

# Program 1 END - Inventory Check


# Program 2 "Helper Functions" - Transaction Calculator

def order_menu():
    clear_screen()
    print("   - Katelyn's Coffee Menu -   ")
    print("1. Specialty Cold Brew - Price: $6.00")
    print("2. Standard Drip - Price: $3.00")
    return input("Is this order a Specialty Cold Brew or a Standard Drip? Enter Corresponding Order Number: ")


def receipt_option():
    receipt = input(
        "Would you like a receipt for this order? (Y/N) ")
    if receipt.upper() == "Y":
        print("Printing receipt...")
        time.sleep(3)
        clear_screen()
        print("    - Receipt -    ")
        print(f"Coffee Type: {coffee_type}")
        print(f"Number of Coffees: {number_of_coffees}")
        print(f"Pastry Bundle: {pastry_option.upper()}")
        print(f"Discount Applied: {discount_rate * 100:.0f}%")
        print(f"Service Tax: ${barista_tax:.2f}")
        print(f"Amount Due: ${order_price:.2f}")
        print(f"Payment Received: ${customer_payment:.2f}")
        if customer_payment > order_price:
            print(f"Change Given: ${change_due:.2f}")
        return receipt

    elif receipt.upper() == "N":
        print("Thank you for your purchase.")
        return receipt
    else:
        return receipt

# EXTRA!!! This function handles the customer's request for a receipt and prints one if they ask for it.


# Program 2 START- Transaction Calculator


def transaction_calculator():
    clear_screen()

    global coffee_type
    global number_of_coffees
    global pastry_option
    global discount_rate
    global barista_tax
    global order_price
    global customer_payment
    global change_due

    number_of_coffees = input("How many coffees are being ordered? ")
    pastry_option = input(
        "Would you like to make this a pastry bundle for an additional $5? (Y/N) ")

    try:
        number_of_coffees = int(number_of_coffees)
        # invalid input testing

    except ValueError:
        print("Invalid input for number of coffees.")
        time.sleep(2)
        print("Restaring transaction calculator...")
        time.sleep(3)
        return transaction_calculator()
        # invalid input testing

    if pastry_option.upper() == "Y":
        pastry_bundle_cost = 5.00
        print(
            f"Pastry bundle added to order for an additional ${pastry_bundle_cost:.2f}.")

    elif pastry_option.upper() == "N":
        pastry_bundle_cost = 0.00
        print("No pastry bundle added to order.")

    else:
        print("Invalid input for pastry bundle option.")
        time.sleep(2)
        print("Restaring transaction calculator...")
        time.sleep(3)
        return transaction_calculator()

    if global_order_option == "1":
        coffee_price = 6.00
        coffee_type = "Specialty Cold Brew"

    elif global_order_option == "2":
        coffee_price = 3.00
        coffee_type = "Standard Drip"

    if number_of_coffees >= 10:
        discount_rate = 0.15

    else:
        discount_rate = 0.00

    order_price = number_of_coffees * coffee_price + pastry_bundle_cost
    discount_value = order_price * discount_rate
    order_price = order_price - discount_value
    barista_tax = order_price * 0.10
    order_price = order_price + barista_tax

    print("Calculating order details...")
    time.sleep(3)
    clear_screen()
    print("    - Order Summary -    ")
    print(f"Coffee Type: {coffee_type}")
    print(f"Number of Coffees: {number_of_coffees}")
    print(f"Pastry Bundle: {pastry_option.upper()}")
    print(f"Discount Applied: {discount_rate * 100:.0f}%")
    print(f"Service Tax: ${barista_tax:.2f}")
    print(f"Amount Due = ${order_price:.2f}")

    # EXTRA!!! This displays an order summary for the customer, so they can clearly see what they are paying for.

    customer_payment = input("Enter payment amount: ")

    try:
        customer_payment = float(customer_payment)

    except ValueError:
        print("Invalid form of payment. Payement amount must equal amount due.")
        time.sleep(2)
        print("Restarting transaction calculator...")
        time.sleep(3)
        return transaction_calculator()

    while customer_payment < order_price:
        print("Error...")
        time.sleep(2)
        print("Insufficient payment amount. Please enter a valid payment amount.")
        time.sleep(2)
        print("Restarting transaction...")
        time.sleep(2)
        clear_screen()
        print(f"Amount Due = ${order_price:.2f}")
        time.sleep(2)
        customer_payment = input(
            f"Enter payment amount: ")
        try:
            customer_payment = float(customer_payment)
        # invalid input testing

        except ValueError:
            print("Invalid form of payment.")
            time.sleep(2)
            print("Restarting transaction calculator...")
            time.sleep(3)
            return transaction_calculator()
        # invalid input testing

    # End While Loop

    if customer_payment == order_price:
        print("Exact payment received. No change due.")
    else:
        change_due = customer_payment - order_price
        print(f"Payment received. Change due: ${change_due:.2f}")

    # EXTRA!!! This displays whether the customer is owed change.

    receipt = receipt_option()
    while receipt.upper() != "Y" and receipt.upper() != "N":
        print("Invalid input for receipt option. Please enter Y or N.")
        time.sleep(2)
        print("Loading...")
        time.sleep(2)
        clear_screen()
        receipt = receipt_option()
    # End While Loop

    # EXTRA!!! Part of receipt logic, reprompts user for valid input (if they do not enter Y or N for the receipt option).

# Program 2 END- Transaction Calculator


# Menu Bootup
menu_option = main_menu()

while menu_option != "3":
    if menu_option != "1" and menu_option != "2":
        print("Error")
        time.sleep(2)
        print("Reloading main menu...")
        time.sleep(3)
        menu_option = main_menu()
    else:
        match_case(menu_option)
        time.sleep(5)
        print("Loading...")
        time.sleep(5)
        print("Reloading main menu...")
        time.sleep(2)
        menu_option = main_menu()
# End While Loop

if menu_option == "3":
    match_case(menu_option)
