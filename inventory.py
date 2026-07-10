import sqlite3

# Connect to database
conn = sqlite3.connect("inventory.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS inventory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    quantity INTEGER,
    price REAL
)
""")

# 🔴 RESET DATA + ID (RUN ONCE THEN REMOVE THESE 2 LINES)
cursor.execute("DELETE FROM inventory")
cursor.execute("DELETE FROM sqlite_sequence WHERE name='inventory'")
conn.commit()


def add_item():
    name = input("Enter item name: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price: "))
    cursor.execute("INSERT INTO inventory (name, quantity, price) VALUES (?, ?, ?)", (name, quantity, price))
    conn.commit()
    print("Item added successfully!")


def update_item():
    item_id = int(input("Enter item ID to update: "))
    quantity = int(input("Enter new quantity: "))
    price = float(input("Enter new price: "))
    cursor.execute("UPDATE inventory SET quantity=?, price=? WHERE id=?", (quantity, price, item_id))
    conn.commit()
    print("Item updated!")


def delete_item():
    item_id = int(input("Enter item ID to delete: "))
    cursor.execute("DELETE FROM inventory WHERE id=?", (item_id,))
    conn.commit()
    print("Item deleted!")


def view_inventory():
    cursor.execute("SELECT * FROM inventory")
    items = cursor.fetchall()
    print("\nID | Name | Quantity | Price")
    print("-" * 35)
    for item in items:
        print(f"{item[0]} | {item[1]} | {item[2]} | {item[3]}")


def search_item():
    name = input("Enter item name to search: ")
    cursor.execute("SELECT * FROM inventory WHERE name LIKE ?", ('%' + name + '%',))
    items = cursor.fetchall()
    for item in items:
        print(item)


def export_to_file():
    cursor.execute("SELECT * FROM inventory")
    items = cursor.fetchall()
    with open("inventory.txt", "w") as f:
        for item in items:
            f.write(f"{item}\n")
    print("Data exported to inventory.txt")


while True:
    print("\n1. Add Item")
    print("2. Update Item")
    print("3. Delete Item")
    print("4. View Inventory")
    print("5. Search Item")
    print("6. Export to File")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_item()
    elif choice == "2":
        update_item()
    elif choice == "3":
        delete_item()
    elif choice == "4":
        view_inventory()
    elif choice == "5":
        search_item()
    elif choice == "6":
        export_to_file()
    elif choice == "7":
        break
    else:
        print("Invalid choice!")

conn.close()