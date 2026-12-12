
from billing import calculate_item_charge, print_bill
import random
from datetime import datetime


def generate_tracking_number():
    return "CR" + datetime.now().strftime("%Y%m%d%H%M%S") + str(random.randint(100, 999))


def save_tracking(tracking, customer, destination, status):
    with open("courier.txt", "a") as file:
        file.write(f"{tracking}|{customer}|{destination}|{status}\n")


def create_bill():

    print("\n--- COURIER BOOKING ---")

    customer = input("Enter customer name: ")
    destination = input("Enter destination: ")

    items = []

    while True:

        name = input("\nEnter parcel name: ")

        while True:
            try:
                quantity = int(input("Enter quantity: "))
                if quantity > 0:
                    break
                print("Quantity must be positive.")
            except ValueError:
                print("Enter a valid whole number.")

        while True:
            try:
                weight = float(input("Enter weight in KG: "))
                if weight > 0:
                    break
                print("Weight must be positive.")
            except ValueError:
                print("Enter valid weight.")

        while True:
            try:
                distance = float(input("Enter distance in KM: "))
                if distance > 0:
                    break
                print("Distance must be positive.")
            except ValueError:
                print("Enter valid distance.")

        charge = calculate_item_charge(weight, distance, quantity)

        item = {
            "name": name,
            "quantity": quantity,
            "weight": weight,
            "distance": distance,
            "charge": charge
        }

        items.append(item)

        choice = input("Add another parcel? (yes/no): ").lower()

        if choice != "yes":
            break

    tracking = generate_tracking_number()

    print_bill(tracking, customer, destination, items)

    save_tracking(tracking, customer, destination, "BOOKED")

    print("\nBill generated successfully!")
    print("Tracking Number:", tracking)


def track_parcel():

    tracking = input("\nEnter tracking number: ").strip()

    try:
        with open("courier.txt", "r") as file:
            records = file.readlines()

    except FileNotFoundError:
        print("No courier records found.")
        return

    for i, record in enumerate(records):

        details = record.strip().split("|")

        if details[0] == tracking:

            print("\nParcel Found!")
            print("Customer:", details[1])
            print("Destination:", details[2])
            print("Current Status:", details[3])

            print("\n1. BOOKED")
            print("2. PICKED UP")
            print("3. IN TRANSIT")
            print("4. OUT FOR DELIVERY")
            print("5. DELIVERED")

            choice = input("Enter new status: ")

            statuses = {
                "1": "BOOKED",
                "2": "PICKED UP",
                "3": "IN TRANSIT",
                "4": "OUT FOR DELIVERY",
                "5": "DELIVERED"
            }

            if choice in statuses:

                details[3] = statuses[choice]

                records[i] = "|".join(details) + "\n"

                with open("courier.txt", "w") as file:
                    file.writelines(records)

                print("Status updated successfully!")

            else:
                print("Invalid choice.")

            return

    print("Tracking number not found.")


def main():

    while True:

        print("\n========== COURIER BILL GENERATOR ==========")
        print("1. Create Courier Bill")
        print("2. Track Parcel / Update Status")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_bill()

        elif choice == "2":
            track_parcel()

        elif choice == "3":
            print("Thank you! Visit Again.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
