
RATE_PER_KG_KM = 0.05
HANDLING_CHARGE = 20
GST_RATE = 0.18


def calculate_item_charge(weight, distance, quantity):
    charge = weight * distance * quantity * RATE_PER_KG_KM
    return round(charge, 2)


def calculate_bill(items):
    subtotal = sum(item["charge"] for item in items)

    handling = sum(item["quantity"] for item in items) * HANDLING_CHARGE

    gst = (subtotal + handling) * GST_RATE

    total = subtotal + handling + gst

    return round(subtotal, 2), round(handling, 2), round(gst, 2), round(total, 2)


def print_bill(tracking, customer, destination, items):

    subtotal, handling, gst, total = calculate_bill(items)

    print("\n======================================")
    print("          COURIER SERVICE BILL")
    print("======================================")

    print(f"Tracking Number : {tracking}")
    print(f"Customer Name   : {customer}")
    print(f"Destination     : {destination}")

    print("--------------------------------------")

    for item in items:
        print(f"Parcel Name : {item['name']}")
        print(f"Quantity    : {item['quantity']}")
        print(f"Weight      : {item['weight']} KG")
        print(f"Distance    : {item['distance']} KM")
        print(f"Charge      : Rs.{item['charge']:.2f}")
        print("--------------------------------------")

    print(f"Subtotal         : Rs.{subtotal:.2f}")
    print(f"Handling Charges : Rs.{handling:.2f}")
    print(f"GST (18%)        : Rs.{gst:.2f}")

    print("--------------------------------------")
    print(f"GRAND TOTAL      : Rs.{total:.2f}")
    print("======================================")
    print("Status: BOOKED")
    print("Thank You!")
