sales = [
    {"order_id": 101, "customer": "Rahul", "city": "Surat", "product": "Laptop", "quantity": 2, "price": 50000},
    {"order_id": 102, "customer": "Priya", "city": "Mumbai", "product": "Mobile", "quantity": 1, "price": 20000},
    {"order_id": 103, "customer": "Rahul", "city": "Surat", "product": "Mouse", "quantity": 3, "price": 500},
    {"order_id": 104, "customer": "Amit", "city": "Delhi", "product": "Laptop", "quantity": 1, "price": 50000},
    {"order_id": 105, "customer": "Priya", "city": "Mumbai", "product": "Keyboard", "quantity": 2, "price": 1500},
    {"order_id": 106, "customer": "Neha", "city": "Surat", "product": "Mobile", "quantity": 2, "price": 20000}
]

def calculate_total_revenue(sales):
    total_revenue = 0

    for order in sales:
        revenue = order["quantity"] * order["price"]
        total_revenue += revenue

    return total_revenue

def calculate_customer_revenue(sales):
    customer_revenue = {}

    for order in sales:
        customer = order["customer"]
        revenue = order["quantity"] * order["price"]

        if customer in customer_revenue:
            customer_revenue[customer] += revenue
        else:
            customer_revenue[customer] = revenue

    return customer_revenue

def find_highest_spending_customer(customer_revenue):
    highest_spending = 0
    highest_customer = None

    for customer, revenue in customer_revenue.items():
        if revenue > highest_spending:
            highest_spending = revenue
            highest_customer = customer

    return highest_customer, highest_spending

def calculate_city_revenue(sales):
    city_revenue = {}

    for order in sales:
        city = order["city"]
        revenue = order["quantity"] * order["price"]

        if city in city_revenue:
            city_revenue[city] += revenue
        else:
            city_revenue[city] = revenue

    return city_revenue

def calculate_product_revenue(sales):
    product_revenue = {}

    for order in sales:
        product = order["product"]
        revenue = order["quantity"] * order["price"]

        if product in product_revenue:
            product_revenue[product] += revenue
        else:
            product_revenue[product] = revenue

    return product_revenue

def calculate_product_quantity(sales):
    product_quantity = {}

    for order in sales:
        product = order["product"]
        quantity = order["quantity"]

        if product in product_quantity:
            product_quantity[product] += quantity
        else:
            product_quantity[product] = quantity

    return product_quantity

def find_best_selling_product(product_quantity):

    highest_quantity = max(product_quantity.values())

    best_products = []

    for product, quantity in product_quantity.items():
        if quantity == highest_quantity:
            best_products.append(product)

    return best_products, highest_quantity

def find_low_selling_products(product_quantity):

    low_selling_products = []

    for product, quantity in product_quantity.items():
        if quantity < 3:
            low_selling_products.append(product)

    return low_selling_products

def count_customer_orders(sales):

    customer_orders = {}

    for order in sales:
        customer = order["customer"]

        if customer in customer_orders:
            customer_orders[customer] += 1
        else:
            customer_orders[customer] = 1

    return customer_orders

def calculate_unique_customers_cities(sales):

    unique_customers = set()
    unique_cities = set()

    for order in sales:
        unique_customers.add(order["customer"])
        unique_cities.add(order["city"])

    return len(unique_customers), len(unique_cities)

def generate_sales_report(sales):

    print("========== SALES REPORT ==========")
    print("\n")

    # 1. Total orders
    total_orders = len(sales)
    print("Total Orders:", total_orders)

    # 2. Unique customers and cities
    unique_customers, unique_cities = calculate_unique_customers_cities(sales)

    print("Unique Customers:", unique_customers)
    print("Unique Cities:", unique_cities)

    # 3. Total revenue
    total_revenue = calculate_total_revenue(sales)
    print(f"\nTotal Revenue: ₹{total_revenue}")

    # 4. Customer-wise revenue
    customer_revenue = calculate_customer_revenue(sales)

    print("\nCustomer Revenue:")
    for customer, revenue in customer_revenue.items():
        print(f"{customer}: ₹{revenue}")

    # 5. Highest-spending customer
    customer, revenue = find_highest_spending_customer(customer_revenue)

    print("\nHighest Spending Customer:", customer)
    print(f"Total Spending: ₹{revenue}")

    # 6. City-wise revenue
    city_revenue = calculate_city_revenue(sales)

    print("\nCity Revenue:")
    for city, revenue in city_revenue.items():
        print(f"{city}: ₹{revenue}")

    # 7. Product-wise revenue
    product_revenue = calculate_product_revenue(sales)

    print("\nProduct Revenue:")
    for product, revenue in product_revenue.items():
        print(f"{product}: ₹{revenue}")

    # 8. Product-wise quantity
    product_quantity = calculate_product_quantity(sales)

    print("\nProduct Quantity:")
    for product, quantity in product_quantity.items():
        print(f"{product}: {quantity}")

    # 9. Best-selling product
    best_products, highest_quantity = find_best_selling_product(product_quantity)

    print("\nBest Selling Product(s):", ", ".join(best_products))
    print("Total Quantity:", highest_quantity)

    # 10. Low-selling products
    low_products = find_low_selling_products(product_quantity)

    print("\nLow Selling Products:", low_products)

    # 11. Customer order count
    customer_orders = count_customer_orders(sales)

    print("\nCustomer Orders:")
    for customer, count in customer_orders.items():
        print(f"{customer}: {count}")

    # 12. Total units sold
    total_products = sum(product_quantity.values())

    print("\nTotal Products Sold:", total_products)

    print("\n==================================")


# Execute the project
generate_sales_report(sales)