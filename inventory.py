import sqlite3

DB_NAME = "inventory.db"


def connect_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS inventory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL
        )
    """)
    conn.commit()
    return conn


def add_item(conn, name, quantity, price):
    cur = conn.cursor()
    cur.execute("INSERT INTO inventory (name, quantity, price) VALUES (?, ?, ?)",
                (name, quantity, price))
    conn.commit()
    print(f"Added: {name}")


def update_item(conn, item_id, quantity=None, price=None):
    cur = conn.cursor()
    if quantity is not None:
        cur.execute("UPDATE inventory SET quantity = ? WHERE id = ?", (quantity, item_id))
    if price is not None:
        cur.execute("UPDATE inventory SET price = ? WHERE id = ?", (price, item_id))
    conn.commit()
    print(f"Updated item ID {item_id}")


def delete_item(conn, item_id):
    cur = conn.cursor()
    cur.execute("DELETE FROM inventory WHERE id = ?", (item_id,))
    conn.commit()
    print(f"Deleted item ID {item_id}")


def view_inventory(conn):
    cur = conn.cursor()
    cur.execute("SELECT * FROM inventory")
    rows = cur.fetchall()
    print("\nID | Name | Quantity | Price")
    print("-" * 35)
    for row in rows:
        print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]}")
    print()


def search_item(conn, name):
    cur = conn.cursor()
    cur.execute("SELECT * FROM inventory WHERE name LIKE ?", (f"%{name}%",))
    rows = cur.fetchall()
    for row in rows:
        print(row)
    return rows


def export_to_file(conn, filename="inventory_export.txt"):
    cur = conn.cursor()
    cur.execute("SELECT * FROM inventory")
    rows = cur.fetchall()
    with open(filename, "w") as f:
        for row in rows:
            f.write(f"{row[0]},{row[1]},{row[2]},{row[3]}\n")
    print(f"Exported to {filename}")


def menu():
    conn = connect_db()
    while True:
        print("""
1. Add Item
2. Update Item
3. Delete Item
4. View Inventory
5. Search Item
6. Export to File
7. Exit
""")
        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Item name: ")
            quantity = int(input("Quantity: "))
            price = float(input("Price: "))
            add_item(conn, name, quantity, price)

        elif choice == "2":
            item_id = int(input("Item ID: "))
            quantity = input("New quantity (leave blank to skip): ")
            price = input("New price (leave blank to skip): ")
            update_item(conn,
                        item_id,
                        int(quantity) if quantity else None,
                        float(price) if price else None)

        elif choice == "3":
            item_id = int(input("Item ID to delete: "))
            delete_item(conn, item_id)

        elif choice == "4":
            view_inventory(conn)

        elif choice == "5":
            name = input("Search name: ")
            search_item(conn, name)

        elif choice == "6":
            export_to_file(conn)

        elif choice == "7":
            print("Exiting...")
            conn.close()
            break

        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    menu()