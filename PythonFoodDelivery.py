# Define menu with items and prices in TK
menu = {
    '1': {'name': 'Tea', 'price': 10},
    '2': {'name': 'Coffee', 'price': 15},
    '3': {'name': 'Water', 'price': 5},
    '4': {'name': 'Burger', 'price': 50},
    '5': {'name': 'Sandwich', 'price': 55}
}


def display_menu():
    print("\nChoose your options (you can select multiple by separating numbers with commas):")
    for key, item in menu.items():
        print(f"[{key}] {item['name']} - {item['price']} TK")


def display_payment_options():
    print("\nChoose your payment method:")
    print("[1] Online Payment")
    print("[2] Card")


def display_online_payment_options():
    print("\nChoose your online payment method:")
    print("[1] Bkash")
    print("[2] Nagad")
    print("[3] Roket")


def print_invoice(order, total_price):
    print("\n" + "="*30)
    print("          INVOICE")
    print("="*30)
    print(f"{'Item':<12}{'Qty':<5}{'Unit':<6}{'Total':<6}")
    print("-"*30)
    for item_line in order:
        name, qty, total = item_line
        unit = total // qty
        print(f"{name:<12}{qty:<5}{unit:<6}{total:<6}")
    print("-"*30)
    print(f"{'Total Price:':<23}{total_price} TK")
    print("="*30 + "\n")


def take_order(first_time):
    if first_time:
        print('                           Welcome to our online food delivery                                    ')

    display_menu()  # Show the menu

    choices = input("\nEnter the numbers of your choices (e.g., 1,2,3 for Tea, Coffee, and Water): ")
    choices_list = choices.split(',')

    order = []  # will store tuples (name, qty, total)
    total_price = 0

    for choice in choices_list:
        choice = choice.strip()
        if choice in menu:
            item = menu[choice]['name']
            price = menu[choice]['price']

            # Ask quantity
            try:
                qty = int(input(f"Enter quantity for {item}: "))
                if qty <= 0:
                    print("Quantity must be at least 1. Defaulting to 1.")
                    qty = 1
            except ValueError:
                print("Invalid quantity, defaulting to 1")
                qty = 1

            total_item_price = price * qty
            order.append((item, qty, total_item_price))
            total_price += total_item_price
        else:
            print(f"Invalid choice: {choice}")

    if order:
        print("\nYou ordered:")
        for item_line in order:
            name, qty, total = item_line
            print(f"{name} x{qty} - {total} TK")

        print(f"\nTotal Price: {total_price} TK")

        # Payment process
        display_payment_options()
        payment_method = input("Enter your choice (1 or 2): ").strip()

        if payment_method == '1':  # Online Payment
            display_online_payment_options()
            online_payment_option = input("Enter the number of your choice (1, 2, or 3): ").strip()
            if online_payment_option == '1':
                print("You have selected Bkash. Thank you!")
            elif online_payment_option == '2':
                print("You have selected Nagad. Thank you!")
            elif online_payment_option == '3':
                print("You have selected Roket. Thank you!")
            else:
                print("Invalid online payment option selected.")
        elif payment_method == '2':  # Card payment
            card_number = input("Enter your card number (this is just a simulation): ")
            print("You have chosen to pay with card. Thank you!")
            print("Processing your card payment...")
        else:
            print("Invalid payment method selected.")

        # Print invoice at the end
        print_invoice(order, total_price)

    else:
        print("No valid items were selected.")


# Main program loop
take_order(first_time=True)

while True:
    another_order = input("\nWould you like to place another order? (yes/no): ").strip().lower()
    if another_order == 'yes':
        take_order(first_time=False)
    elif another_order == 'no':
        print("Thank you for using our online food delivery system! Goodbye!")
        break
    else:
        print("Invalid input, please type 'yes' or 'no'.")
