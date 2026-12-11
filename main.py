# Sunrise Hotel Booking System


import tkinter as tk
from datetime import datetime
import requests


# Room class  stores one rooms number, category, price, and availability
class Room:
    def __init__(self, room_number, room_type, price):
        self.room_number = room_number
        self.room_type = room_type
        self.price = price
        self.available = True

    # Update availability when the room is booked or released
    def update_status(self, status):
        self.available = status

    # Return room information for the rooms table
    def get_details(self):
        status = "Available" if self.available else "Booked"
        return (self.room_number, self.room_type, self.price, status)


# Booking class stores customer details and the selected room
class Booking:
    def __init__(self, booking_id, customer_name, contact_number,
                 check_in_date, nights, room):
        self.booking_id = booking_id
        self.customer_name = customer_name
        self.contact_number = contact_number
        self.check_in_date = check_in_date
        self.nights = nights
        self.room = room
        self.status = "Confirmed"
        self.total_bill = room.price * nights

    # Return reservation details for the bookings table
    def get_details(self):
        return (self.booking_id, self.customer_name, self.contact_number,
                self.room.room_number, self.room.room_type,
                self.check_in_date, self.nights, self.status,
                self.total_bill)


# Hotel class: manages rooms, bookings, and booking rules
class Hotel:
    def __init__(self):
        # Create the sample hotel rooms and their nightly prices
        self.rooms = [
            Room("101", "Single", 55),
            Room("102", "Single", 55),
            Room("103", "Single", 55),
            Room("201", "Double", 85),
            Room("202", "Double", 85),
            Room("203", "Double", 85),
            Room("301", "Suite", 140),
            Room("302", "Suite", 140)
        ]
        self.bookings = []
        self.next_booking_id = 1

    # Return rooms that can currently be booked
    def get_available_rooms(self):
        available_rooms = []
        for room in self.rooms:
            if room.available:
                available_rooms.append(room)
        return available_rooms

    # Find a room by its room number
    def find_room(self, room_number):
        for room in self.rooms:
            if room.room_number == room_number:
                return room
        return None

    # Find a reservation by its booking ID
    def find_booking(self, booking_id):
        for booking in self.bookings:
            if booking.booking_id == booking_id:
                return booking
        return None

    # Validate customer details, date format, and number of nights
    def validate_booking(self, customer_name, contact_number,
                         check_in_date, nights):
        if customer_name.strip() == "":
            return False, "Please enter the customer name."

        if contact_number.strip() == "":
            return False, "Please enter the contact number."

        # Accept contact numbers containing digits only
        if not contact_number.isdigit():
            return False, "Contact number must contain digits only."

        # Parse the date to reject impossible calendar dates
        try:
            booking_date = datetime.strptime(check_in_date.strip(), "%d/%m/%Y")
        except ValueError:
            return False, "Date must be a valid date in DD/MM/YYYY format."

        if booking_date.year < 2026:
            return False, "Please enter a date in 2026 or later."

        # Check that the number of nights is a positive whole number
        try:
            nights_number = int(nights)
        except (ValueError, TypeError):
            return False, "Number of nights must be a whole number."

        if nights_number <= 0:
            return False, "Number of nights must be more than zero."

        return True, ""

    # Create a reservation after validation and update room availability
    def make_booking(self, room_number, customer_name, contact_number,
                     check_in_date, nights):
        valid, message = self.validate_booking(
            customer_name, contact_number, check_in_date, nights
        )
        if not valid:
            raise ValueError(message)

        room = self.find_room(room_number)
        if room is None:
            raise ValueError("Room does not exist.")

        if not room.available:
            raise ValueError("This room is already booked.")

        booking = Booking(
            self.next_booking_id, customer_name.strip(),
            contact_number.strip(), check_in_date.strip(),
            int(nights), room
        )
        self.bookings.append(booking)
        room.update_status(False)
        self.next_booking_id += 1
        return booking

    # Cancel a confirmed reservation and release its room
    def cancel_booking(self, booking_id):
        booking = self.find_booking(booking_id)
        if booking is None:
            raise ValueError("Booking was not found.")

        if booking.status == "Cancelled":
            raise ValueError("This booking is already cancelled.")

        booking.status = "Cancelled"
        booking.room.update_status(True)
        return booking

    # Return confirmed reservations only
    def get_current_bookings(self):
        current = []
        for booking in self.bookings:
            if booking.status == "Confirmed":
                current.append(booking)
        return current


# ExchangeRateAPI class gets live currency rates from an external REST API
class ExchangeRateAPI:
    def get_gbp_rates(self):
        # Send a GET request and return the response as JSON data.
        api_url = "https://api.frankfurter.app/latest?from=GBP&to=EUR,USD"
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()
        return response.json()


# HotelApp class provides the graphical interface using basic Tkinter widgets
class HotelApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sunrise Hotel - Room Booking System")
        self.root.geometry("1050x700")
        self.root.minsize(900, 600)
        self.root.configure(bg="#F4EBDD")
        self.hotel = Hotel()

        # Display the hotel name in the application header
        header = tk.Frame(root, bg="#355C4B", pady=16)
        header.pack(fill="x")
        tk.Label(header, text="SUNRISE HOTEL",
                 font=("Arial", 22, "bold"), fg="#FFF9EF",
                 bg="#355C4B").pack()
        tk.Label(header, text="Hotel Room Booking System",
                 font=("Arial", 11), fg="#E8E0D2",
                 bg="#355C4B").pack(pady=3)

        # Add navigation buttons for each system feature
        menu = tk.Frame(root, bg="#F4EBDD")
        menu.pack(pady=14)
        button_style = {
            "width": 18, "font": ("Arial", 10, "bold"),
            "bg": "#D5C4A1", "fg": "#263D32",
            "activebackground": "#C5B18A", "relief": "raised", "pady": 7
        }
        tk.Button(menu, text="Available Rooms",
                  command=self.show_rooms, **button_style).grid(row=0, column=0, padx=5)
        tk.Button(menu, text="Make a Booking",
                  command=self.show_booking_form, **button_style).grid(row=0, column=1, padx=5)
        tk.Button(menu, text="Cancel Booking",
                  command=self.show_cancel_form, **button_style).grid(row=0, column=2, padx=5)
        tk.Button(menu, text="Current Bookings",
                  command=self.show_bookings, **button_style).grid(row=0, column=3, padx=5)
        tk.Button(menu, text="Exchange Rates",
                  command=self.show_exchange_rates, **button_style).grid(row=0, column=4, padx=5)

        # Display the selected screen inside the content panel
        self.content = tk.Frame(root, bg="#FFFDF8", padx=15, pady=12)
        self.content.pack(fill="both", expand=True, padx=22, pady=(0, 20))
        self.show_rooms()

    # Remove the previous screen before displaying another one
    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    # Create a simple table using Frames and Labels
    def create_table(self, headings, widths):
        table_frame = tk.Frame(self.content, bg="#FFFDF8")
        table_frame.pack(fill="x", pady=8)
        for column in range(len(headings)):
            heading = tk.Label(
                table_frame, text=headings[column], width=widths[column],
                font=("Arial", 9, "bold"), bg="#E5D8C1",
                fg="#263D32", relief="solid", bd=1, padx=2, pady=8
            )
            heading.grid(row=0, column=column, sticky="nsew")
        return table_frame

    # Add one row of information to a table
    def add_table_row(self, table, row_number, values, widths):
        for column in range(len(values)):
            cell = tk.Label(
                table, text=str(values[column]), width=widths[column],
                font=("Arial", 9), bg="#FFFDF8", fg="#263D32",
                relief="solid", bd=1, padx=2, pady=7
            )
            cell.grid(row=row_number, column=column, sticky="nsew")

    # Display room numbers, room types, prices, and availability
    def show_rooms(self):
        self.clear_content()
        tk.Label(self.content, text="Room Availability",
                 font=("Arial", 16, "bold"), fg="#355C4B",
                 bg="#FFFDF8").pack(pady=8)
        widths = (18, 20, 22, 18)
        table = self.create_table(
            ("Room Number", "Room Type", "Price / Night (£)", "Status"), widths
        )
        for row_number, room in enumerate(self.hotel.rooms, start=1):
            self.add_table_row(table, row_number, room.get_details(), widths)
        tk.Label(self.content,
                 text="Select 'Make a Booking' to reserve an available room.",
                 font=("Arial", 10), bg="#FFFDF8", fg="#355C4B").pack(pady=8)

    # Display the form for entering customer and reservation details
    def show_booking_form(self):
        self.clear_content()
        tk.Label(self.content, text="Make a Booking",
                 font=("Arial", 16, "bold"), fg="#355C4B",
                 bg="#FFFDF8").pack(pady=8)
        form = tk.Frame(self.content, bg="#FFFDF8")
        form.pack(pady=12)

        tk.Label(form, text="Customer name:", bg="#FFFDF8").grid(row=0, column=0, sticky="e", padx=8, pady=7)
        name_entry = tk.Entry(form, width=30)
        name_entry.grid(row=0, column=1, pady=7)
        tk.Label(form, text="Contact number:", bg="#FFFDF8").grid(row=1, column=0, sticky="e", padx=8, pady=7)
        contact_entry = tk.Entry(form, width=30)
        contact_entry.grid(row=1, column=1, pady=7)
        tk.Label(form, text="Check-in date (DD/MM/YYYY):", bg="#FFFDF8").grid(row=2, column=0, sticky="e", padx=8, pady=7)
        date_entry = tk.Entry(form, width=30)
        date_entry.grid(row=2, column=1, pady=7)
        tk.Label(form, text="Number of nights:", bg="#FFFDF8").grid(row=3, column=0, sticky="e", padx=8, pady=7)
        nights_entry = tk.Entry(form, width=30)
        nights_entry.grid(row=3, column=1, pady=7)
        tk.Label(form, text="Available room:", bg="#FFFDF8").grid(row=4, column=0, sticky="e", padx=8, pady=7)

        available = self.hotel.get_available_rooms()
        room_values = [
            room.room_number + " - " + room.room_type +
            " - £" + str(room.price) + " per night" for room in available
        ]
        room_choice = tk.StringVar()
        if room_values:
            room_choice.set(room_values[0])
        else:
            room_choice.set("No rooms available")
        room_menu = tk.OptionMenu(
            form, room_choice, *(room_values if room_values else ["No rooms available"])
        )
        room_menu.config(width=27, bg="#E5D8C1", fg="#263D32")
        room_menu.grid(row=4, column=1, pady=7)

        result_label = tk.Label(self.content, text="", font=("Arial", 10, "bold"),
                                bg="#FFFDF8", fg="#355C4B")
        result_label.pack(pady=5)

        # Save the booking after checking the selected room and entered details
        def save_booking():
            if not room_values:
                result_label.config(text="There are no available rooms.", fg="#A33A32")
                return
            room_number = room_choice.get().split(" - ")[0]
            try:
                booking = self.hotel.make_booking(
                    room_number, name_entry.get(), contact_entry.get(),
                    date_entry.get(), nights_entry.get()
                )
                result_label.config(
                    text="Booking confirmed. Booking ID: " + str(booking.booking_id) +
                    " | Total bill: £" + str(booking.total_bill), fg="#355C4B"
                )
                self.root.after(1200, self.show_rooms)
            except ValueError as error:
                result_label.config(text=str(error), fg="#A33A32")

        tk.Button(form, text="Confirm Booking", width=22,
                  bg="#D5C4A1", fg="#263D32",
                  command=save_booking).grid(row=5, column=0, columnspan=2, pady=15)
        tk.Label(self.content,
                 text="The total bill is calculated using room price × number of nights.",
                 font=("Arial", 10), bg="#FFFDF8", fg="#355C4B").pack(pady=5)

    # Display the form used to cancel a reservation by booking ID
    def show_cancel_form(self):
        self.clear_content()
        tk.Label(self.content, text="Cancel a Booking",
                 font=("Arial", 16, "bold"), fg="#355C4B",
                 bg="#FFFDF8").pack(pady=12)
        form = tk.Frame(self.content, bg="#FFFDF8")
        form.pack(pady=15)
        tk.Label(form, text="Booking ID:", bg="#FFFDF8").grid(row=0, column=0, padx=8, pady=8)
        booking_entry = tk.Entry(form, width=25)
        booking_entry.grid(row=0, column=1, padx=8, pady=8)
        result_label = tk.Label(self.content, text="", font=("Arial", 10, "bold"),
                                bg="#FFFDF8", fg="#355C4B")
        result_label.pack(pady=5)

        # Cancel the selected reservation and display the result
        def cancel():
            try:
                booking_id = int(booking_entry.get())
                booking = self.hotel.cancel_booking(booking_id)
                result_label.config(
                    text="Booking " + str(booking.booking_id) + " cancelled. Room " +
                    booking.room.room_number + " is now available.", fg="#355C4B"
                )
                self.root.after(1200, self.show_rooms)
            except ValueError as error:
                result_label.config(text=str(error), fg="#A33A32")

        tk.Button(form, text="Cancel Booking", width=20,
                  bg="#D5C4A1", fg="#263D32",
                  command=cancel).grid(row=1, column=0, columnspan=2, pady=12)
        tk.Label(self.content,
                 text="Enter the booking ID shown when the reservation was confirmed.",
                 bg="#FFFDF8", fg="#355C4B").pack(pady=8)

    # Display all reservations that are still confirmed
    def show_bookings(self):
        self.clear_content()
        tk.Label(self.content, text="Current Bookings",
                 font=("Arial", 16, "bold"), fg="#355C4B",
                 bg="#FFFDF8").pack(pady=8)
        widths = (7, 15, 12, 7, 9, 11, 7, 10, 9)
        table = self.create_table(
            ("ID", "Customer", "Contact", "Room", "Room Type",
             "Check-in", "Nights", "Status", "Bill (£)"), widths
        )
        bookings = self.hotel.get_current_bookings()
        for row_number, booking in enumerate(bookings, start=1):
            self.add_table_row(table, row_number, booking.get_details(), widths)
        if not bookings:
            tk.Label(self.content, text="There are no current bookings.",
                     font=("Arial", 11), bg="#FFFDF8", fg="#355C4B").pack(pady=10)

    # Request live currency rates from the external API and display the JSON result
    def show_exchange_rates(self):
        self.clear_content()
        tk.Label(self.content, text="Live Exchange Rates",
                 font=("Arial", 16, "bold"), fg="#355C4B",
                 bg="#FFFDF8").pack(pady=8)
        result_label = tk.Label(
            self.content, text="Connecting to exchange-rate service...",
            font=("Arial", 10), bg="#FFFDF8", fg="#355C4B"
        )
        result_label.pack(pady=15)

        try:
            data = ExchangeRateAPI().get_gbp_rates()
            rates = data["rates"]
            rate_text = (
                "Base currency: " + data["base"] + "\n" +
                "Date: " + data["date"] + "\n\n" +
                "1 GBP = " + str(rates["EUR"]) + " EUR\n" +
                "1 GBP = " + str(rates["USD"]) + " USD"
            )
            result_label.config(text=rate_text, fg="#355C4B")
        except requests.RequestException:
            result_label.config(
                text="Could not connect to the API. Please check your internet connection.",
                fg="#A33A32"
            )
        except (KeyError, TypeError):
            result_label.config(
                text="The API returned data in an unexpected format.",
                fg="#A33A32"
            )
        tk.Label(
            self.content,
            text="Rates are retrieved from an external service and may change.",
            font=("Arial", 9), bg="#FFFDF8", fg="#6B6B6B"
        ).pack(pady=8)


# Start the application when this file is run directly
if __name__ == "__main__":
    main_window = tk.Tk()
    app = HotelApp(main_window)
    main_window.mainloop()
