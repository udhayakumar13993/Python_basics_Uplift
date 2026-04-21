import csv

# Initial inventory_list Dictionary
inventory_list = {
    "PROD001": {
        "name": "Laptop",
        "category": "Electronics",
        "price": 999.99,
        "stock": 50,
        "daily_sales": [5, 3, 7, 4, 6]
    }
}


# 1. Add Product
def add_product(inventory_list, product_id, name, category, price, stock):
    if product_id in inventory_list:
        return f"{product_id} already exists."

    inventory_list[product_id] = {
        "name": name,
        "category": category,
        "price": price,
        "stock": stock,
        "daily_sales": []
    }
    return f"{product_id} added successfully."


# 2. Record Sale
def record_sale(inventory_list, product_id, quantity):
    if product_id not in inventory_list:
        return "Product not found."

    product = inventory_list[product_id]

    if quantity > product["stock"]:
        return "Insufficient stock."

    product["stock"] -= quantity
    product["daily_sales"].append(quantity)

    return f"Sale recorded for {product['name']} ({quantity} units)."


# 3. Calculate Sales Velocity
def calculate_sales_velocity(inventory_list, product_id):
    if product_id not in inventory_list:
        return 0

    sales = inventory_list[product_id]["daily_sales"]

    if not sales:
        return 0

    return sum(sales) / len(sales)


# 4. Predict Stockout Days
def predict_stockout_days(inventory_list, product_id):
    if product_id not in inventory_list:
        return None

    velocity = calculate_sales_velocity(inventory_list, product_id)

    if velocity == 0:
        return float("inf")

    stock = inventory_list[product_id]["stock"]
    return round(stock / velocity, 2)


# 5. Get Low Stock Products
def get_low_stock_products(inventory_list, threshold_days=7):
    low_stock = []

    for product_id in inventory_list:
        days_left = predict_stockout_days(inventory_list, product_id)

        if days_left <= threshold_days:
            low_stock.append((product_id, inventory_list[product_id]["name"], days_left))

    return low_stock


# 6. Calculate Category Sales
def calculate_category_sales(inventory_list):
    category_sales = {}

    for product in inventory_list.values():
        category = product["category"]
        total_sales = sum(product["daily_sales"])

        if category not in category_sales:
            category_sales[category] = 0

        category_sales[category] += total_sales

    return category_sales


# 7. Generate Reorder Report
def generate_reorder_report(inventory_list):
    report = []

    for product_id, product in inventory_list.items():
        velocity = calculate_sales_velocity(inventory_list, product_id)
        days_left = predict_stockout_days(inventory_list, product_id)

        if days_left <= 7:
            reorder_qty = int(velocity * 14)  # reorder for next 14 days demand

            report.append({
                "product_id": product_id,
                "name": product["name"],
                "current_stock": product["stock"],
                "days_left": days_left,
                "recommended_reorder_qty": reorder_qty
            })

    return report



add_product(inventory_list, "PROD002", "Mouse", "Electronics", 25.99, 100)
add_product(inventory_list, "PROD003", "Chair", "Furniture", 149.99, 20)

record_sale(inventory_list, "PROD002", 10)
record_sale(inventory_list, "PROD002", 8)
record_sale(inventory_list, "PROD003", 3)

print("Sales Velocity Laptop:", calculate_sales_velocity(inventory_list, "PROD001"))
print("Stockout Days Laptop:", predict_stockout_days(inventory_list, "PROD001"))

print("\nLow Stock Products:")
print(get_low_stock_products(inventory_list))

print("\nCategory Sales:")
print(calculate_category_sales(inventory_list))

print("\nReorder Report:")
for item in generate_reorder_report(inventory_list):
    print(item)



def save_inventory_list_to_csv(inventory_list, filename="inventory_list_report.csv"):
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        # Header
        writer.writerow([
            "Product ID",
            "Name",
            "Category",
            "Price",
            "Stock",
            "Daily Sales"
        ])

        # Rows
        for product_id, product in inventory_list.items():
            writer.writerow([
                product_id,
                product["name"],
                product["category"],
                product["price"],
                product["stock"],
                ",".join(map(str, product["daily_sales"]))
            ])

    print(f"inventory_list saved successfully to {filename}")



save_inventory_list_to_csv(inventory_list)