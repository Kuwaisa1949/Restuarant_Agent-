
import json
import csv
import os
import uuid
from datetime import datetime, date, timedelta


# --------------------------------------------------
# 1. FILE PATHS AND KNOWLEDGE BASE
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

KNOWLEDGE_BASE_FILE = os.path.join(BASE_DIR, "knowledge_base.json")
ORDERS_FILE = os.path.join(BASE_DIR, "orders.csv")
RESERVATIONS_FILE = os.path.join(BASE_DIR, "reservations.csv")
COMPLAINTS_FILE = os.path.join(BASE_DIR, "complaints.csv")


def load_knowledge_base():
    """Load restaurant information and menu from JSON."""
    with open(KNOWLEDGE_BASE_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


KB = load_knowledge_base()


# --------------------------------------------------
# 2. CSV FILE INITIALIZATION
# --------------------------------------------------

def initialize_csv_files():
    """Create CSV files with their required columns if missing."""

    csv_files = {
        ORDERS_FILE: [
            "order_id", "name", "email", "address", "items",
            "quantity", "total", "status", "created_at"
        ],
        RESERVATIONS_FILE: [
            "reservation_id", "name", "email", "date",
            "start_time", "party_size", "table_no", "status"
        ],
        COMPLAINTS_FILE: [
            "complaint_id", "order_id", "description",
            "status", "created_at"
        ]
    }

    for file_path, headers in csv_files.items():
        if not os.path.exists(file_path):
            with open(file_path, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(headers)


def read_csv(file_path):
    """Read records from a CSV file."""
    with open(file_path, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def append_csv(file_path, record):
    """Append one record to a CSV file."""
    with open(file_path, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=record.keys())
        writer.writerow(record)


initialize_csv_files()


# --------------------------------------------------
# 3. MENU FUNCTIONS
# --------------------------------------------------

def get_menu():
    """Return the complete restaurant menu."""
    return KB["menu"]


def find_menu_item(item_name):
    """Find a menu item by its name or code."""
    search_name = item_name.strip().lower()

    for category, items in KB["menu"].items():
        for item in items:
            if (
                item["name"].lower() == search_name
                or item["code"].lower() == search_name
            ):
                return item

    return None


def calculate_order_total(items):
    """
    Calculate the total price of ordered items.

    Expected format:
    [
        {"name": "Chicken Biryani", "quantity": 2}
    ]
    """
    total = 0
    order_details = []

    for entry in items:
        menu_item = find_menu_item(entry["name"])
        quantity = int(entry["quantity"])

        if menu_item is None:
            raise ValueError(f"Menu item not found: {entry['name']}")

        if quantity < 1:
            raise ValueError("Quantity must be at least 1.")

        if quantity > KB["delivery"]["maximum_quantity_per_item"]:
            raise ValueError("Maximum quantity per item is 20.")

        subtotal = menu_item["price"] * quantity
        total += subtotal

        order_details.append({
            "name": menu_item["name"],
            "quantity": quantity,
            "unit_price": menu_item["price"],
            "subtotal": subtotal
        })

    return {
        "items": order_details,
        "total": total
    }


# --------------------------------------------------
# 4. ORDER FUNCTIONS
# --------------------------------------------------

def generate_id(prefix):
    """Generate a unique ID for an order or reservation."""
    return f"{prefix}-{uuid.uuid4().hex[:8].upper()}"


def create_order(name, email, address, items):
    """Validate and save a new customer order."""

    if not name.strip():
        raise ValueError("Customer name is required.")

    if "@" not in email or "." not in email.split("@")[-1]:
        raise ValueError("Please provide a valid email address.")

    if not address.strip():
        raise ValueError("Delivery address is required.")

    calculation = calculate_order_total(items)

    if calculation["total"] < KB["delivery"]["minimum_order"]:
        raise ValueError(
            f"Minimum order amount is Rs. "
            f"{KB['delivery']['minimum_order']}."
        )

    order_id = generate_id("ORD")

    record = {
        "order_id": order_id,
        "name": name,
        "email": email,
        "address": address,
        "items": json.dumps(calculation["items"]),
        "quantity": sum(item["quantity"] for item in calculation["items"]),
        "total": calculation["total"],
        "status": "Confirmed",
        "created_at": datetime.now().isoformat(timespec="seconds")
    }

    append_csv(ORDERS_FILE, record)

    return {
        "order_id": order_id,
        "total": calculation["total"],
        "items": calculation["items"],
        "status": "Confirmed"
    }


def get_order_status(order_id):
    """Find an order and return its status."""
    for order in read_csv(ORDERS_FILE):
        if order["order_id"].lower() == order_id.strip().lower():
            return order

    return None


def cancel_order(order_id):
    """Cancel an order within the allowed cancellation window."""

    orders = read_csv(ORDERS_FILE)
    updated = False

    for order in orders:
        if order["order_id"].lower() == order_id.strip().lower():

            if order["status"] == "Cancelled":
                return "This order is already cancelled."

            created_at = datetime.fromisoformat(order["created_at"])
            elapsed = datetime.now() - created_at

            allowed_minutes = KB["orders"]["cancellation_window_minutes"]

            if elapsed > timedelta(minutes=allowed_minutes):
                return "The cancellation window has expired."

            order["status"] = "Cancelled"
            updated = True
            break

    if not updated:
        return "Order ID not found."

    save_csv(ORDERS_FILE, orders)

    return "Order cancelled successfully."


def save_csv(file_path, records):
    """Rewrite a CSV file with updated records."""
    if not records:
        return

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)


# --------------------------------------------------
# 5. RESERVATION FUNCTIONS
# --------------------------------------------------

def get_all_tables():
    """Convert table categories into a list of available table details."""
    tables = []

    for table_type, details in KB["tables"].items():
        for number in details["numbers"]:
            tables.append({
                "table_no": number,
                "seats": details["seats"],
                "location": details["location"]
            })

    return tables


def is_valid_reservation_date(reservation_date):
    """Check that the reservation date is not in the past or too far ahead."""

    selected_date = date.fromisoformat(reservation_date)
    today = date.today()

    maximum_date = today + timedelta(
        days=KB["reservations"]["advance_booking_days"]
    )

    return today <= selected_date <= maximum_date


def get_opening_hours(reservation_date):
    """Return opening and closing times for the selected date."""

    selected_date = date.fromisoformat(reservation_date)

    if selected_date.weekday() == 4:
        return KB["opening_hours"]["Friday"]

    return KB["opening_hours"]["Saturday_to_Thursday"]


def is_valid_reservation_time(reservation_date, start_time):
    """Check whether a reservation time is within restaurant hours."""

    hours = get_opening_hours(reservation_date)

    selected_time = datetime.strptime(start_time, "%H:%M").time()
    opening_time = datetime.strptime(hours["open"], "%H:%M").time()
    closing_time = datetime.strptime(hours["last_reservation"], "%H:%M").time()

    return opening_time <= selected_time <= closing_time


def find_available_table(reservation_date, start_time, party_size):
    """Find the smallest suitable table without overlapping bookings."""

    if party_size < 1:
        return None

    if party_size > KB["reservations"]["maximum_party_size"]:
        return None

    reservations = read_csv(RESERVATIONS_FILE)

    requested_start = datetime.combine(
        date.fromisoformat(reservation_date),
        datetime.strptime(start_time, "%H:%M").time()
    )

    duration = timedelta(
        minutes=KB["reservations"]["duration_minutes"]
    )

    requested_end = requested_start + duration

    booked_tables = set()

    for reservation in reservations:
        if (
            reservation["date"] == reservation_date
            and reservation["status"] == "Confirmed"
        ):
            existing_start = datetime.combine(
                date.fromisoformat(reservation["date"]),
                datetime.strptime(
                    reservation["start_time"], "%H:%M"
                ).time()
            )

            existing_end = existing_start + duration

            overlaps = (
                requested_start < existing_end
                and requested_end > existing_start
            )

            if overlaps:
                booked_tables.add(int(reservation["table_no"]))

    suitable_tables = [
        table for table in get_all_tables()
        if table["seats"] >= party_size
        and table["table_no"] not in booked_tables
    ]

    suitable_tables.sort(
        key=lambda table: (table["seats"], table["table_no"])
    )

    if suitable_tables:
        return suitable_tables[0]

    return None


def create_reservation(name, email, reservation_date, start_time, party_size):
    """Validate and save a new table reservation."""

    if not name.strip():
        raise ValueError("Customer name is required.")

    if "@" not in email or "." not in email.split("@")[-1]:
        raise ValueError("Please provide a valid email address.")

    if not is_valid_reservation_date(reservation_date):
        raise ValueError("Choose a date within the next 30 days.")

    if not is_valid_reservation_time(reservation_date, start_time):
        raise ValueError("The selected time is outside reservation hours.")

    party_size = int(party_size)

    if party_size < 1 or party_size > 10:
        raise ValueError("Party size must be between 1 and 10.")

    table = find_available_table(
        reservation_date, start_time, party_size
    )

    if table is None:
        raise ValueError(
            "No suitable table is available at this time. "
            "Please choose another time."
        )

    reservation_id = generate_id("RES")

    record = {
        "reservation_id": reservation_id,
        "name": name,
        "email": email,
        "date": reservation_date,
        "start_time": start_time,
        "party_size": party_size,
        "table_no": table["table_no"],
        "status": "Confirmed"
    }

    append_csv(RESERVATIONS_FILE, record)

    return {
        "reservation_id": reservation_id,
        "table_no": table["table_no"],
        "status": "Confirmed"
    }


def cancel_reservation(reservation_id):
    """Cancel an existing reservation."""

    reservations = read_csv(RESERVATIONS_FILE)

    for reservation in reservations:
        if reservation["reservation_id"].lower() == reservation_id.strip().lower():

            if reservation["status"] == "Cancelled":
                return "This reservation is already cancelled."

            reservation["status"] = "Cancelled"
            save_csv(RESERVATIONS_FILE, reservations)

            return "Reservation cancelled successfully."

    return "Reservation ID not found."


# --------------------------------------------------
# 6. COMPLAINT FUNCTIONS
# --------------------------------------------------

def register_complaint(order_id, description):
    """Verify an order and register a complaint."""

    if not description.strip():
        raise ValueError("Please describe your complaint.")

    order = get_order_status(order_id)

    if order is None:
        raise ValueError("Invalid Order ID. We cannot find this order.")

    created_at = datetime.fromisoformat(order["created_at"])

    elapsed = datetime.now() - created_at

    allowed_hours = KB["complaints"]["submission_window_hours"]

    if elapsed > timedelta(hours=allowed_hours):
        raise ValueError("The complaint submission window has expired.")

    complaint_id = generate_id("CMP")

    record = {
        "complaint_id": complaint_id,
        "order_id": order_id,
        "description": description,
        "status": "Under Review",
        "created_at": datetime.now().isoformat(timespec="seconds")
    }

    append_csv(COMPLAINTS_FILE, record)

    return {
        "complaint_id": complaint_id,
        "status": "Under Review",
        "message": (
            "Your complaint has been recorded. "
            "A manager will review it within 2 working days."
        )
    }
