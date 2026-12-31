
# OOP Library Management System: Event Ticket Booking

class Event:
    def __init__(self, event_id, name, price, available_seats):
        self.event_id = event_id
        self.name = name
        self.price = price
        self.available_seats = available_seats

    def display_event(self):
        print(f"Event ID: {self.event_id}")
        print(f"Event Name: {self.name}")
        print(f"Ticket Price: Rs.{self.price}")
        print(f"Available Seats: {self.available_seats}")


class Booking:
    def __init__(self, customer_name, event, tickets):
        self.customer_name = customer_name
        self.event = event
        self.tickets = tickets

    def book_ticket(self):
        if self.tickets > 0 and self.tickets <= self.event.available_seats:
            self.event.available_seats -= self.tickets
            total = self.tickets * self.event.price

            print("\nBooking Successful!")
            print("Customer:", self.customer_name)
            print("Event:", self.event.name)
            print("Tickets:", self.tickets)
            print("Total Amount: Rs.", total)
        else:
            print("\nBooking Failed! Invalid ticket quantity or seats unavailable.")


class EventBookingSystem:
    def __init__(self):
        self.events = [
            Event(1, "Music Concert", 500, 50),
            Event(2, "Tech Conference", 800, 30),
            Event(3, "Comedy Show", 300, 40)
        ]

    def show_events(self):
        print("\n===== AVAILABLE EVENTS =====")
        for event in self.events:
            event.display_event()
            print("--------------------")

    def start_booking(self):
        self.show_events()

        try:
            name = input("Enter Customer Name: ")
            event_id = int(input("Enter Event ID: "))
            tickets = int(input("Enter Number of Tickets: "))

            for event in self.events:
                if event.event_id == event_id:
                    booking = Booking(name, event, tickets)
                    booking.book_ticket()
                    return

            print("Invalid Event ID!")

        except ValueError:
            print("Please enter valid information.")


system = EventBookingSystem()
system.start_booking()
