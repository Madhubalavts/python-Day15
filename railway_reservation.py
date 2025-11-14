class BookingFullError(Exception):
    """Custom exception raised when no seats are available."""
    pass


class RailwayReservation:
    def __init__(self):
        # seat types with limited availability
        self.seats = {
            "Sleeper": 3,
            "AC": 2,
            "General": 5
        }
        self.tickets = []   # store booked tickets

    def book_ticket(self):
        try:
            name = input("Enter passenger name: ").strip()
            if not name.isalpha():   # Name must contain only letters
                raise ValueError("Invalid name! Only alphabets allowed.")

            print("\nAvailable Seat Types:")
            for index, seat in enumerate(self.seats, start=1):
                print(f"{index}. {seat} (Available: {self.seats[seat]})")

            seat_choice = int(input("Select seat type (number): "))
            seat_types = list(self.seats.keys())

            if seat_choice < 1 or seat_choice > len(seat_types):
                raise IndexError("Invalid seat selection!")

            seat_type = seat_types[seat_choice - 1]

            if self.seats[seat_type] == 0:
                raise BookingFullError(f"{seat_type} seats are sold out!")

            destination = input("Enter destination: ").strip()
            if destination == "":
                raise ValueError("Destination cannot be empty!")

            # booking successful
            self.seats[seat_type] -= 1
            ticket = {"name": name, "destination": destination, "seat": seat_type}
            self.tickets.append(ticket)

            print("\nTicket booked successfully!")
            print(f"Name: {name}, Destination: {destination}, Seat: {seat_type}")

        except ValueError as e:
            print("Error:", e)
        except IndexError as e:
            print("Error:", e)
        except BookingFullError as e:
            print("Error:", e)

    def cancel_ticket(self):
        try:
            if not self.tickets:
                print("\nNo tickets to cancel!")
                return

            name = input("Enter passenger name to cancel ticket: ").strip()

            for ticket in self.tickets:
                if ticket["name"].lower() == name.lower():
                    self.seats[ticket["seat"]] += 1
                    self.tickets.remove(ticket)
                    print("Ticket cancelled successfully!")
                    return

            print("No ticket found under that name.")

        except Exception:
            print("Unexpected error occurred during cancellation.")

    def view_tickets(self):
        if not self.tickets:
            print("\nNo tickets booked yet.")
            return

        print("\n--- Booked Tickets ---")
        for t in self.tickets:
            print(f"Name: {t['name']}, Destination: {t['destination']}, Seat: {t['seat']}")


# =======================
# MAIN MENU
# =======================

system = RailwayReservation()

while True:
    print("\n🚆 Railway Reservation System")
    print("1. Book Ticket")
    print("2. Cancel Ticket")
    print("3. View Ticket Details")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            system.book_ticket()
        elif choice == 2:
            system.cancel_ticket()
        elif choice == 3:
            system.view_tickets()
        elif choice == 4:
            print("Thank you for using Railway Reservation System! 😊")
            break
        else:
            print("Invalid choice! Enter a number between 1–4.")

    except ValueError:
        print("Error: Please enter a valid number!")
