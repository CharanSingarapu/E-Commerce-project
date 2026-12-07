# E-COMMERCE MANAGEMENT SYSTEM
# Product Details
products = {
    101: {"name": "Laptop", "price": 45000, "stock": 5},
    102: {"name": "Mobile", "price": 18000, "stock": 10},
    103: {"name": "Headphones", "price": 1500, "stock": 15},
    104: {"name": "Keyboard", "price": 800, "stock": 20},
    105: {"name": "Mouse", "price": 500, "stock": 25}
}
# Empty Lists
cart = []
orders = []
# 1. Display Products
def display_products():
    print("\n========== AVAILABLE PRODUCTS ==========")
    for product_id, details in products.items():
        print("Product ID:", product_id)
        print("Name:", details["name"])
        print("Price:", details["price"])
        print("Stock:", details["stock"])
        print("---------------------------------")
# 2. Search Products
def search_product():
    product_id = int(input("Enter Product ID: "))
    if product_id in products:
        print("Product Name:", products[product_id]["name"])
        print("Price:", products[product_id]["price"])
        print("Stock:", products[product_id]["stock"])
    else:
        print("Product not found!")
# 3. Add to Cart
def add_to_cart():
    product_id = int(input("Enter Product ID: "))
    quantity = int(input("Enter Quantity: "))
    if product_id in products:
        if quantity > 0 and quantity <= products[product_id]["stock"]:
            item = {
                "product_id": product_id,
                "name": products[product_id]["name"],
                "price": products[product_id]["price"],
                "quantity": quantity
            }
            cart.append(item)
            products[product_id]["stock"] -= quantity
            print("Product added to cart!")
        else:
            print("Invalid quantity or insufficient stock!")
    else:
        print("Product not found!")
# 4. View Cart
def view_cart():
    total = 0
    if len(cart) == 0:
        print("Your cart is empty!")
    else:
        print("\n========== YOUR CART ==========")
        for item in cart:
            print("Product:", item["name"])
            print("Price:", item["price"])
            print("Quantity:", item["quantity"])
            amount = item["price"] * item["quantity"]
            print("Amount:", amount)
            print("-------------------------")
            total = total + amount
        print("Total Bill:", total)
# 5. Remove from Cart
def remove_from_cart():
    product_id = int(input("Enter Product ID to remove: "))
    for item in cart:
        if item["product_id"] == product_id:
            products[product_id]["stock"] += item["quantity"]
            cart.remove(item)
            print("Product removed successfully!")
            return
    print("Product not found in cart!")
# 6. Checkout
def checkout():
    if len(cart) == 0:
        print("Your cart is empty!")
        return
    customer_name = input("Enter Customer Name: ")
    mobile = input("Enter Mobile Number: ")
    total = 0
    for item in cart:
        total = total + item["price"] * item["quantity"]
    if total >= 50000:
        discount = total * 10 / 100
    elif total >= 20000:
        discount = total * 5 / 100
    else:
        discount = 0
    final_amount = total - discount
    print("\n========== BILL DETAILS ==========")
    print("Customer Name:", customer_name)
    print("Mobile Number:", mobile)
    print("Total Amount:", total)
    print("Discount:", discount)
    print("Final Amount:", final_amount)
    order = {
        "customer_name": customer_name,
        "mobile": mobile,
        "total": total,
        "discount": discount,
        "final_amount": final_amount
    }
    orders.append(order)
    print("\nOrder placed successfully!")
    cart.clear()
# 7. View Orders
def view_orders():
    if len(orders) == 0:
        print("No orders found!")
    else:
        print("\n========== ORDER DETAILS ==========")
        for order in orders:
            print("Customer Name:", order["customer_name"])
            print("Mobile:", order["mobile"])
            print("Total:", order["total"])
            print("Discount:", order["discount"])
            print("Final Amount:", order["final_amount"])
            print("---------------------------------")
# 8. Main Menu
while True:
    print("\n===== E-COMMERCE MANAGEMENT SYSTEM =====")
    print("1. View Products")
    print("2. Search Products")
    print("3. Add to Cart")
    print("4. View Cart")
    print("5. Remove from Cart")
    print("6. Checkout")
    print("7. View Orders")
    print("8. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        display_products()
    elif choice == "2":
        search_product()
    elif choice == "3":
        add_to_cart()
    elif choice == "4":
        view_cart()
    elif choice == "5":
        remove_from_cart()
    elif choice == "6":
        checkout()
    elif choice == "7":
        view_orders()
    elif choice == "8":
        print("Thank you for shopping!")
        break
    else:
        print("Invalid choice! Please try again.")
