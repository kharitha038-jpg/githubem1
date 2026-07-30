"""
===============================================================================
                     DRINKS SHOP BILLING SYSTEM (DSA)
===============================================================================
Description : A beginner-friendly, menu-driven Python console application 
              for managing a Drinks Shop billing process using Data Structures 
              and Algorithms (DSA) concepts.
Features    : 
  - Data Structures: Dictionaries (Menu) and Lists (Cart)
  - Algorithms     : Linear Search (Searching items) & Sorting (sorted())
  - Robust Input   : Exception handling (try-except) & Input validations
  - Billing        : Professional receipt generation with GST & Discounts
===============================================================================
"""

import datetime
import random


# =============================================================================
# DATA STRUCTURE INITIALIZATION
# =============================================================================
# 1. DICTIONARY: Used to store the drinks menu where:
#    Key   -> Drink Name (String)
#    Value -> Price (Float)
MENU = {
    "Espresso": 3.50,
    "Cappuccino": 4.50,
    "Iced Latte": 5.00,
    "Matcha Green Tea": 5.50,
    "Bubble Milk Tea": 6.00,
    "Fresh Lemonade": 4.00,
    "Hot Chocolate": 4.25,
    "Berry Smoothie": 5.75,
    "Iced Americano": 3.75,
    "Peach Cold Brew": 4.75
}

# 2. LIST: Used as a dynamic array to represent the shopping cart.
#    Each element in the list is a dictionary containing item details:
#    {"name": str, "price": float, "quantity": int}
cart = []


# =============================================================================
# HELPER / DSA FUNCTIONS
# =============================================================================

def linear_search_menu(menu, drink_name):
    """
    ALGORITHM: Linear Search (Menu)
    ------------------------------
    Iterates through the menu dictionary keys sequentially to find a match.
    Performs case-insensitive matching for user convenience.

    Parameters:
        menu (dict): Dictionary of drinks and their prices.
        drink_name (str): Name of the drink to search for.

    Returns:
        tuple: (exact_drink_name, price) if found, else (None, None)
    """
    search_key = drink_name.strip().lower()
    for item, price in menu.items():
        if item.lower() == search_key:
            return item, price
    return None, None


def linear_search_cart(cart_list, drink_name):
    """
    ALGORITHM: Linear Search (Cart)
    ------------------------------
    Iterates through the list of dictionaries (cart) to locate an item index.

    Parameters:
        cart_list (list): Shopping cart list.
        drink_name (str): Name of the drink to search.

    Returns:
        int: Index of the item in the cart list if found, else -1
    """
    search_key = drink_name.strip().lower()
    for index, item in enumerate(cart_list):
        if item["name"].lower() == search_key:
            return index
    return -1


def display_menu(menu):
    """
    FEATURE 1: Display Menu
    -----------------------
    Displays all available drinks with their unit prices in a tabular format.

    Parameters:
        menu (dict): Dictionary containing drinks menu.
    """
    print("\n" + "=" * 45)
    print(f"{'DRINKS MENU':^45}")
    print("=" * 45)
    print(f"{'S.No.':<8}{'Drink Name':<25}{'Price ($)':>12}")
    print("-" * 45)
    
    for i, (drink, price) in enumerate(menu.items(), start=1):
        print(f"{i:<8}{drink:<25}{price:>12.2f}")
        
    print("=" * 45)


def add_item_to_cart(cart_list, menu):
    """
    FEATURE 2: Add Item to Cart
    ---------------------------
    - Allows user to select a drink from the menu.
    - Validates quantity input (must be integer > 0).
    - If item already exists in cart, updates quantity.
    - Else appends a new item dictionary to the cart list.
    """
    print("\n--- ADD ITEM TO CART ---")
    drink_input = input("Enter drink name to add: ").strip()

    # Perform Linear Search to check if drink exists in menu
    exact_name, price = linear_search_menu(menu, drink_input)

    if exact_name is None:
        print(f"Error: '{drink_input}' is not available in the menu.")
        return

    # Validate Quantity
    try:
        qty = int(input(f"Enter quantity for '{exact_name}': "))
        if qty <= 0:
            print("Error: Quantity must be a positive integer greater than zero.")
            return
    except ValueError:
        print("Invalid input! Quantity must be a valid integer number.")
        return

    # Check if item already in cart using Linear Search
    cart_index = linear_search_cart(cart_list, exact_name)

    if cart_index != -1:
        # Item exists -> Update quantity
        cart_list[cart_index]["quantity"] += qty
        new_qty = cart_list[cart_index]["quantity"]
        print(f"Success: Updated '{exact_name}' quantity in cart to {new_qty}.")
    else:
        # Item is new -> Append to cart list
        cart_list.append({
            "name": exact_name,
            "price": price,
            "quantity": qty
        })
        print(f"Success: Added {qty} x '{exact_name}' to cart.")


def remove_item_from_cart(cart_list):
    """
    FEATURE 3: Remove Item from Cart
    --------------------------------
    Removes a target drink from the shopping cart list using Linear Search.
    """
    print("\n--- REMOVE ITEM FROM CART ---")
    if not cart_list:
        print("Your cart is empty! Nothing to remove.")
        return

    drink_input = input("Enter drink name to remove: ").strip()
    index = linear_search_cart(cart_list, drink_input)

    if index != -1:
        removed_item = cart_list.pop(index)
        print(f"Success: '{removed_item['name']}' removed from your cart.")
    else:
        print(f"Error: '{drink_input}' was not found in your cart.")


def update_quantity(cart_list):
    """
    FEATURE 4: Update Quantity
    --------------------------
    Modifies the quantity of an item already present in the cart.
    Allows setting a new valid quantity (> 0).
    """
    print("\n--- UPDATE ITEM QUANTITY ---")
    if not cart_list:
        print("Your cart is empty! Nothing to update.")
        return

    drink_input = input("Enter drink name to update quantity: ").strip()
    index = linear_search_cart(cart_list, drink_input)

    if index == -1:
        print(f"Error: '{drink_input}' is not present in your cart.")
        return

    current_qty = cart_list[index]["quantity"]
    item_name = cart_list[index]["name"]
    print(f"Current quantity for '{item_name}': {current_qty}")

    try:
        new_qty = int(input("Enter new quantity: "))
        if new_qty <= 0:
            print("Error: Quantity must be a positive integer. To remove, use Option 3.")
            return
        cart_list[index]["quantity"] = new_qty
        print(f"Success: Quantity for '{item_name}' updated to {new_qty}.")
    except ValueError:
        print("Invalid input! Quantity must be a valid integer.")


def view_cart(cart_list):
    """
    FEATURE 5: View Cart
    --------------------
    Prints a formatted table displaying all items in the cart, along with
    their unit price, quantity, subtotal, and the current overall subtotal.
    """
    print("\n" + "=" * 60)
    print(f"{'YOUR SHOPPING CART':^60}")
    print("=" * 60)

    if not cart_list:
        print("Your cart is currently empty.")
        print("=" * 60)
        return

    print(f"{'Item Name':<25}{'Unit Price ($)':>14}{'Qty':>8}{'Subtotal ($)':>13}")
    print("-" * 60)

    total_amount = 0.0
    for item in cart_list:
        subtotal = item["price"] * item["quantity"]
        total_amount += subtotal
        print(f"{item['name']:<25}{item['price']:>14.2f}{item['quantity']:>8}{subtotal:>13.2f}")

    print("-" * 60)
    print(f"{'CURRENT CART TOTAL:':<47} ${total_amount:>10.2f}")
    print("=" * 60)


def search_drink(menu):
    """
    FEATURE 6: Search Drink
    -----------------------
    Uses Linear Search to check if a specific drink exists in the menu
    and displays its availability status and price.
    """
    print("\n--- SEARCH DRINK ---")
    query = input("Enter drink name to search: ").strip()
    
    exact_name, price = linear_search_menu(menu, query)

    if exact_name:
        print("\n[RESULT FOUND]")
        print(f"Drink Name   : {exact_name}")
        print(f"Availability : In Stock")
        print(f"Price        : ${price:.2f}")
    else:
        print(f"\n[RESULT NOT FOUND] '{query}' is currently not on our menu.")


def sort_menu_by_price(menu):
    """
    FEATURE 7: Sort Menu
    --------------------
    DSA CONCEPT: Uses Python's built-in sorted() function (Timsort)
    to sort the menu dictionary items based on prices in ascending order.
    """
    print("\n" + "=" * 45)
    print(f"{'MENU SORTED BY PRICE (ASCENDING)':^45}")
    print("=" * 45)

    # Sorting dictionary items by value (price, element at index 1)
    sorted_menu = sorted(menu.items(), key=lambda item: item[1])

    print(f"{'Rank':<8}{'Drink Name':<25}{'Price ($)':>12}")
    print("-" * 45)

    for rank, (drink, price) in enumerate(sorted_menu, start=1):
        print(f"{rank:<8}{drink:<25}{price:>12.2f}")

    print("=" * 45)


def generate_final_bill(cart_list):
    """
    FEATURE 8: Generate Final Bill
    ------------------------------
    Displays a professionally aligned final tax invoice including:
      - Shop Details, Bill Number, Date & Time
      - Itemized Breakdown (Name, Quantity, Unit Price, Subtotal)
      - Grand Total
      - GST (5%)
      - Discount (10% if Grand Total > $20)
      - Final Amount Payable
    Clears the cart after billing is completed.
    """
    print("\n--- GENERATE FINAL BILL ---")

    if not cart_list:
        print("Error: Cart is empty! Add items before generating a bill.")
        return

    # Metadata Generation
    bill_no = f"BILL-{random.randint(1000, 9999)}"
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\n" + "=" * 65)
    print(f"{'BOBA & BREW DRINKS SHOP':^65}")
    print(f"{'123 Gourmet Street, Flavortown':^65}")
    print(f"{'Phone: +1 (800) 555-BREW':^65}")
    print("=" * 65)
    print(f"Bill No   : {bill_no:<25} Date & Time: {now}")
    print("-" * 65)
    print(f"{'Item Name':<24}{'Qty':>6}{'Unit Price ($)':>16}{'Subtotal ($)':>17}")
    print("-" * 65)

    grand_total = 0.0
    for item in cart_list:
        subtotal = item["price"] * item["quantity"]
        grand_total += subtotal
        print(f"{item['name']:<24}{item['quantity']:>6}{item['price']:>16.2f}{subtotal:>17.2f}")

    print("-" * 65)
    print(f"{'Subtotal Amount:':<48} ${grand_total:>14.2f}")

    # Calculations
    gst = grand_total * 0.05
    
    # Discount rule: 10% discount if subtotal exceeds $20.00
    if grand_total > 20.0:
        discount = grand_total * 0.10
        discount_text = "Discount (10% on >$20):"
    else:
        discount = 0.0
        discount_text = "Discount (0%):"

    final_amount = grand_total + gst - discount

    print(f"{'GST (5%):':<48} ${gst:>14.2f}")
    print(f"{discount_text:<48} -${discount:>14.2f}")
    print("=" * 65)
    print(f"{'FINAL AMOUNT PAYABLE:':<48} ${final_amount:>14.2f}")
    print("=" * 65)
    print(f"{'Thank you for visiting Boba & Brew!':^65}")
    print(f"{'Have a refreshing day!':^65}")
    print("=" * 65 + "\n")

    # Clear shopping cart after successful billing
    cart_list.clear()
    print("Notice: Bill generated successfully. Shopping cart cleared.")


# =============================================================================
# MAIN MENU CONTROLLER
# =============================================================================

def main():
    """
    Main function providing the console menu interface and workflow control.
    """
    while True:
        print("\n" + "=" * 45)
        print(f"{'MAIN MENU - DRINKS SHOP':^45}")
        print("=" * 45)
        print("1. Display Menu")
        print("2. Add Item to Cart")
        print("3. Remove Item from Cart")
        print("4. Update Item Quantity in Cart")
        print("5. View Cart")
        print("6. Search Drink")
        print("7. Sort Menu by Price (Ascending)")
        print("8. Generate Final Bill")
        print("9. Exit Program")
        print("=" * 45)

        try:
            choice = int(input("Enter your choice (1-9): "))
            
            if choice == 1:
                display_menu(MENU)
            elif choice == 2:
                display_menu(MENU)
                add_item_to_cart(cart, MENU)
            elif choice == 3:
                remove_item_from_cart(cart)
            elif choice == 4:
                update_quantity(cart)
            elif choice == 5:
                view_cart(cart)
            elif choice == 6:
                search_drink(MENU)
            elif choice == 7:
                sort_menu_by_price(MENU)
            elif choice == 8:
                generate_final_bill(cart)
            elif choice == 9:
                print("\nThank you for using Drinks Shop Billing System. Goodbye!")
                break
            else:
                print("\nInvalid choice! Please select a number between 1 and 9.")
                
        except ValueError:
            print("\nInvalid input! Please enter a numeric choice (1-9).")


if __name__ == "__main__":
    main()
