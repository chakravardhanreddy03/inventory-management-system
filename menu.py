from services.inventory_service import InventoryService


def display_menu():
    print("\n" + "=" * 40)
    print("    INVENTORY MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Stock In")
    print("7. Stock Out")
    print("8. Exit")
    print("=" * 40)


def run():
    inventory = InventoryService()

    while True:
        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            inventory.add_product()

        elif choice == "2":
            inventory.view_products()

        elif choice == "3":
            inventory.search_product()

        elif choice == "4":
            inventory.update_product()

        elif choice == "5":
            inventory.delete_product()

        elif choice == "6":
            inventory.stock_in()

        elif choice == "7":
            inventory.stock_out()

        elif choice == "8":
            print("Thank you for using Inventory Management System!")
            break

        else:
            print("Invalid choice! Please try again.")