def add_product():
    name = input("Enter product name: ")
    quantity = input("Enter quantity: ")
    price = input("Enter price: ")

    with open("inventory.txt", "a") as file:
        file.write(name + "," + quantity + "," + price + "\n")

    print("Product added!")
def view_products():
    try:
        with open("inventory.txt", "r") as file:
            print("\nInventory List:")
            for line in file:
                name, quantity, price = line.strip().split(",")
                print("Name:", name, "| Qty:", quantity, "| Price:", price)
    except:
        print("No products found.")
def update_product():
    name = input("Enter product name to update: ")
    updated = False

    try:
        with open("inventory.txt", "r") as file:
            lines = file.readlines()

        with open("inventory.txt", "w") as file:
            for line in lines:
                pname, quantity, price = line.strip().split(",")

                if pname == name:
                    new_qty = input("Enter new quantity: ")
                    new_price = input("Enter new price: ")
                    file.write(pname + "," + new_qty + "," + new_price + "\n")
                    updated = True
                else:
                    file.write(line)

        if updated:
            print("Product updated!")
        else:
            print("Product not found.")

    except:
        print("Error updating product.")
def delete_product():
    name = input("Enter product name to delete: ")
    deleted = False

    try:
        with open("inventory.txt", "r") as file:
            lines = file.readlines()

        with open("inventory.txt", "w") as file:
            for line in lines:
                pname, quantity, price = line.strip().split(",")

                if pname != name:
                    file.write(line)
                else:
                    deleted = True

        if deleted:
            print("Product deleted!")
        else:
            print("Product not found.")

    except:
        print("Error deleting product.")
while True:
    print("\n1. Add Product")
    print("2. View Products")
    print("3. Update Product")
    print("4. Delete Product")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_product()
    elif choice == "2":
        view_products()
    elif choice == "3":
        update_product()
    elif choice == "4":
        delete_product()
    elif choice == "5":
        print("Exit")
        break
    else:
        print("Invalid choice")