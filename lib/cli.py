from lib.database import create_session
from lib.helpers import VenueManager, EventManager, AttendeeManager, BookingManager

class EventBookingCLI:
    def __init__(self):
        # Initialize session and managers in the __init__ method
        self.session = create_session()
        self.venue_manager = VenueManager(self.session)
        self.event_manager = EventManager(self.session)
        self.attendee_manager = AttendeeManager(self.session)
        self.booking_manager = BookingManager(self.session)
    
    def main_menu(self):
        while True:
            print("\n=== EVENT BOOKING SYSTEM ===")
            print("1. Venue Management")
            print("2. Event Management")
            print("3. Attendee Management")
            print("4. Booking Management")
            print("5. Exit")
            
            choice = input("\nEnter your choice (1-5): ").strip()
            
            if choice == '1':
                self.venue_menu()
            elif choice == '2':
                self.event_menu()
            elif choice == '3':
                self.attendee_menu()
            elif choice == '4':
                self.booking_menu()
            elif choice == '5':
                print("Thank you for using the Event Booking System!")
                self.session.close()
                break
            else:
                print("Invalid choice! Please try again.")
    
    def venue_menu(self):
        while True:
            print("\n=== VENUE MANAGEMENT ===")
            print("1. Add Venue")
            print("2. View All Venues")
            print("3. Update Venue")
            print("4. Delete Venue")
            print("5. Back to Main Menu")
            
            choice = input("\nEnter your choice (1-5): ").strip()
            
            if choice == '1':
                self.add_venue()
            elif choice == '2':
                self.view_venues()
            elif choice == '3':
                self.update_venue()
            elif choice == '4':
                self.delete_venue()
            elif choice == '5':
                break
            else:
                print("Invalid choice! Please try again.")
    
    def event_menu(self):
        while True:
            print("\n=== EVENT MANAGEMENT ===")
            print("1. Add Event")
            print("2. View All Events")
            print("3. Update Event")
            print("4. Delete Event")
            print("5. Back to Main Menu")
            
            choice = input("\nEnter your choice (1-5): ").strip()
            
            if choice == '1':
                self.add_event()
            elif choice == '2':
                self.view_events()
            elif choice == '3':
                self.update_event()
            elif choice == '4':
                self.delete_event()
            elif choice == '5':
                break
            else:
                print("Invalid choice! Please try again.")
    
    def attendee_menu(self):
        while True:
            print("\n=== ATTENDEE MANAGEMENT ===")
            print("1. Add Attendee")
            print("2. View All Attendees")
            print("3. Update Attendee")
            print("4. Delete Attendee")
            print("5. Back to Main Menu")
            
            choice = input("\nEnter your choice (1-5): ").strip()
            
            if choice == '1':
                self.add_attendee()
            elif choice == '2':
                self.view_attendees()
            elif choice == '3':
                self.update_attendee()
            elif choice == '4':
                self.delete_attendee()
            elif choice == '5':
                break
            else:
                print("Invalid choice! Please try again.")
    
    def booking_menu(self):
        while True:
            print("\n=== BOOKING MANAGEMENT ===")
            print("1. Create Booking")
            print("2. View All Bookings")
            print("3. Update Booking")
            print("4. Cancel Booking")
            print("5. Back to Main Menu")
            
            choice = input("\nEnter your choice (1-5): ").strip()
            
            if choice == '1':
                self.create_booking()
            elif choice == '2':
                self.view_bookings()
            elif choice == '3':
                self.update_booking()
            elif choice == '4':
                self.cancel_booking()
            elif choice == '5':
                break
            else:
                print("Invalid choice! Please try again.")
    
    # Venue methods
    def add_venue(self):
        print("\n--- Add New Venue ---")
        name = input("Enter venue name: ").strip()
        address = input("Enter venue address: ").strip()
        try:
            capacity = int(input("Enter venue capacity: "))
        except ValueError:
            print("Invalid capacity! Please enter a number.")
            return
        
        contact_info = input("Enter contact info: ").strip()
        
        success = self.venue_manager.add_venue(name, address, capacity, contact_info)
        if success:
            print("Venue added successfully!")
        else:
            print("Failed to add venue.")
    
    def view_venues(self):
        print("\n--- All Venues ---")
        venues = self.venue_manager.get_all_venues()
        if not venues:
            print("No venues found.")
            return
        
        for venue in venues:
            print(f"ID: {venue.id}")
            print(f"Name: {venue.name}")
            print(f"Address: {venue.address}")
            print(f"Capacity: {venue.capacity}")
            print(f"Contact: {venue.contact_info}")
            print("-" * 40)
    
    def update_venue(self):
        print("\n--- Update Venue ---")
        try:
            venue_id = int(input("Enter venue ID to update: "))
        except ValueError:
            print("Invalid ID! Please enter a number.")
            return
        
        venue = self.venue_manager.get_venue_by_id(venue_id)
        if not venue:
            print("Venue not found!")
            return
        
        print(f"Current venue: {venue.name}")
        name = input(f"Enter new name (current: {venue.name}): ").strip()
        address = input(f"Enter new address (current: {venue.address}): ").strip()
        capacity_str = input(f"Enter new capacity (current: {venue.capacity}): ").strip()
        contact_info = input(f"Enter new contact info (current: {venue.contact_info}): ").strip()
        
        # Use current values if input is empty
        if not name:
            name = venue.name
        if not address:
            address = venue.address
        if not capacity_str:
            capacity = venue.capacity
        else:
            try:
                capacity = int(capacity_str)
            except ValueError:
                print("Invalid capacity! Using current value.")
                capacity = venue.capacity
        if not contact_info:
            contact_info = venue.contact_info
        
        success = self.venue_manager.update_venue(venue_id, name, address, capacity, contact_info)
        if success:
            print("Venue updated successfully!")
        else:
            print("Failed to update venue.")
    
    def delete_venue(self):
        print("\n--- Delete Venue ---")
        try:
            venue_id = int(input("Enter venue ID to delete: "))
        except ValueError:
            print("Invalid ID! Please enter a number.")
            return
        
        venue = self.venue_manager.get_venue_by_id(venue_id)
        if not venue:
            print("Venue not found!")
            return
        
        confirm = input(f"Are you sure you want to delete '{venue.name}'? (y/N): ").strip().lower()
        if confirm == 'y':
            success = self.venue_manager.delete_venue(venue_id)
            if success:
                print("Venue deleted successfully!")
            else:
                print("Failed to delete venue.")
        else:
            print("Deletion cancelled.")
    
    # Event methods
    def add_event(self):
        print("\n--- Add New Event ---")
        
        # First, show available venues
        venues = self.venue_manager.get_all_venues()
        if not venues:
            print("No venues available! Please add a venue first.")
            return
        
        print("Available venues:")
        for venue in venues:
            print(f"ID: {venue.id} - {venue.name} (Capacity: {venue.capacity})")
        
        name = input("\nEnter event name: ").strip()
        description = input("Enter event description: ").strip()
        
        # Get event date
        date_str = input("Enter event date (YYYY-MM-DD HH:MM): ").strip()
        try:
            from datetime import datetime
            event_date = datetime.strptime(date_str, "%Y-%m-%d %H:%M")
        except ValueError:
            print("Invalid date format! Please use YYYY-MM-DD HH:MM")
            return
        
        try:
            price = float(input("Enter ticket price: "))
            available_tickets = int(input("Enter number of available tickets: "))
            venue_id = int(input("Enter venue ID: "))
        except ValueError:
            print("Invalid input! Please enter valid numbers.")
            return
        
        # Verify venue exists
        venue = self.venue_manager.get_venue_by_id(venue_id)
        if not venue:
            print("Invalid venue ID!")
            return
        
        success = self.event_manager.add_event(name, description, event_date, price, available_tickets, venue_id)
        if success:
            print("Event added successfully!")
        else:
            print("Failed to add event.")
    
    def view_events(self):
        print("\n--- All Events ---")
        events = self.event_manager.get_all_events()
        if not events:
            print("No events found.")
            return
        
        for event in events:
            print(f"ID: {event.id}")
            print(f"Name: {event.name}")
            print(f"Description: {event.description}")
            print(f"Date: {event.event_date}")
            print(f"Price: ${event.price}")
            print(f"Available Tickets: {event.available_tickets}")
            print(f"Venue: {event.venue.name if event.venue else 'N/A'}")
            print("-" * 40)
    
    def update_event(self):
        print("\n--- Update Event ---")
        try:
            event_id = int(input("Enter event ID to update: "))
        except ValueError:
            print("Invalid ID! Please enter a number.")
            return
        
        event = self.event_manager.get_event_by_id(event_id)
        if not event:
            print("Event not found!")
            return
        
        print(f"Current event: {event.name}")
        
        # Show available venues
        venues = self.venue_manager.get_all_venues()
        print("\nAvailable venues:")
        for venue in venues:
            print(f"ID: {venue.id} - {venue.name}")
        
        name = input(f"Enter new name (current: {event.name}): ").strip()
        description = input(f"Enter new description (current: {event.description}): ").strip()
        date_str = input(f"Enter new date (current: {event.event_date}, format: YYYY-MM-DD HH:MM): ").strip()
        price_str = input(f"Enter new price (current: {event.price}): ").strip()
        tickets_str = input(f"Enter new available tickets (current: {event.available_tickets}): ").strip()
        venue_id_str = input(f"Enter new venue ID (current: {event.venue_id}): ").strip()
        
        # Use current values if input is empty
        if not name:
            name = event.name
        if not description:
            description = event.description
        
        if not date_str:
            event_date = event.event_date
        else:
            try:
                from datetime import datetime
                event_date = datetime.strptime(date_str, "%Y-%m-%d %H:%M")
            except ValueError:
                print("Invalid date format! Using current value.")
                event_date = event.event_date
        
        if not price_str:
            price = event.price
        else:
            try:
                price = float(price_str)
            except ValueError:
                print("Invalid price! Using current value.")
                price = event.price
        
        if not tickets_str:
            available_tickets = event.available_tickets
        else:
            try:
                available_tickets = int(tickets_str)
            except ValueError:
                print("Invalid tickets! Using current value.")
                available_tickets = event.available_tickets
        
        if not venue_id_str:
            venue_id = event.venue_id
        else:
            try:
                venue_id = int(venue_id_str)
            except ValueError:
                print("Invalid venue ID! Using current value.")
                venue_id = event.venue_id
        
        success = self.event_manager.update_event(event_id, name, description, event_date, price, available_tickets, venue_id)
        if success:
            print("Event updated successfully!")
        else:
            print("Failed to update event.")
    
    def delete_event(self):
        print("\n--- Delete Event ---")
        try:
            event_id = int(input("Enter event ID to delete: "))
        except ValueError:
            print("Invalid ID! Please enter a number.")
            return
        
        event = self.event_manager.get_event_by_id(event_id)
        if not event:
            print("Event not found!")
            return
        
        confirm = input(f"Are you sure you want to delete '{event.name}'? (y/N): ").strip().lower()
        if confirm == 'y':
            success = self.event_manager.delete_event(event_id)
            if success:
                print("Event deleted successfully!")
            else:
                print("Failed to delete event.")
        else:
            print("Deletion cancelled.")
    
    # Attendee methods
    def add_attendee(self):
        print("\n--- Add New Attendee ---")
        name = input("Enter attendee name: ").strip()
        email = input("Enter attendee email: ").strip()
        phone = input("Enter phone number (optional): ").strip()
        
        if not phone:
            phone = None
        
        success = self.attendee_manager.add_attendee(name, email, phone)
        if success:
            print("Attendee added successfully!")
        else:
            print("Failed to add attendee.")
    
    def view_attendees(self):
        print("\n--- All Attendees ---")
        attendees = self.attendee_manager.get_all_attendees()
        if not attendees:
            print("No attendees found.")
            return
        
        for attendee in attendees:
            print(f"ID: {attendee.id}")
            print(f"Name: {attendee.name}")
            print(f"Email: {attendee.email}")
            print(f"Phone: {attendee.phone or 'N/A'}")
            print("-" * 40)
    
    def update_attendee(self):
        print("\n--- Update Attendee ---")
        try:
            attendee_id = int(input("Enter attendee ID to update: "))
        except ValueError:
            print("Invalid ID! Please enter a number.")
            return
        
        attendee = self.attendee_manager.get_attendee_by_id(attendee_id)
        if not attendee:
            print("Attendee not found!")
            return
        
        print(f"Current attendee: {attendee.name}")
        name = input(f"Enter new name (current: {attendee.name}): ").strip()
        email = input(f"Enter new email (current: {attendee.email}): ").strip()
        phone = input(f"Enter new phone (current: {attendee.phone or 'N/A'}): ").strip()
        
        # Use current values if input is empty
        if not name:
            name = attendee.name
        if not email:
            email = attendee.email
        if not phone:
            phone = attendee.phone
        
        success = self.attendee_manager.update_attendee(attendee_id, name, email, phone)
        if success:
            print("Attendee updated successfully!")
        else:
            print("Failed to update attendee.")
    
    def delete_attendee(self):
        print("\n--- Delete Attendee ---")
        try:
            attendee_id = int(input("Enter attendee ID to delete: "))
        except ValueError:
            print("Invalid ID! Please enter a number.")
            return
        
        attendee = self.attendee_manager.get_attendee_by_id(attendee_id)
        if not attendee:
            print("Attendee not found!")
            return
        
        confirm = input(f"Are you sure you want to delete '{attendee.name}'? (y/N): ").strip().lower()
        if confirm == 'y':
            success = self.attendee_manager.delete_attendee(attendee_id)
            if success:
                print("Attendee deleted successfully!")
            else:
                print("Failed to delete attendee.")
        else:
            print("Deletion cancelled.")
    
    # Booking methods
    def create_booking(self):
        print("\n--- Create New Booking ---")
        
        # Show available attendees
        attendees = self.attendee_manager.get_all_attendees()
        if not attendees:
            print("No attendees found! Please add an attendee first.")
            return
        
        print("Available attendees:")
        for attendee in attendees:
            print(f"ID: {attendee.id} - {attendee.name} ({attendee.email})")
        
        # Show available events
        events = self.event_manager.get_all_events()
        if not events:
            print("No events found! Please add an event first.")
            return
        
        print("\nAvailable events:")
        for event in events:
            print(f"ID: {event.id} - {event.name} (${event.price}, {event.available_tickets} tickets left)")
        
        try:
            attendee_id = int(input("\nEnter attendee ID: "))
            event_id = int(input("Enter event ID: "))
            tickets_booked = int(input("Enter number of tickets to book: "))
        except ValueError:
            print("Invalid input! Please enter valid numbers.")
            return
        
        # Verify attendee and event exist
        attendee = self.attendee_manager.get_attendee_by_id(attendee_id)
        event = self.event_manager.get_event_by_id(event_id)
        
        if not attendee:
            print("Invalid attendee ID!")
            return
        if not event:
            print("Invalid event ID!")
            return
        
        success = self.booking_manager.create_booking(attendee_id, event_id, tickets_booked)
        if success:
            total_cost = event.price * tickets_booked
            print(f"Booking created successfully! Total cost: ${total_cost}")
        else:
            print("Failed to create booking.")
    
    def view_bookings(self):
        print("\n--- All Bookings ---")
        bookings = self.booking_manager.get_all_bookings()
        if not bookings:
            print("No bookings found.")
            return
        
        for booking in bookings:
            print(f"ID: {booking.id}")
            print(f"Attendee: {booking.attendee.name if booking.attendee else 'N/A'}")
            print(f"Event: {booking.event.name if booking.event else 'N/A'}")
            print(f"Tickets: {booking.tickets_booked}")
            print(f"Total Cost: ${booking.total_cost}")
            print(f"Booking Date: {booking.booking_date}")
            print(f"Status: {booking.status}")
            print("-" * 40)
    
    def update_booking(self):
        print("\n--- Update Booking ---")
        try:
            booking_id = int(input("Enter booking ID to update: "))
        except ValueError:
            print("Invalid ID! Please enter a number.")
            return
        
        booking = self.booking_manager.get_booking_by_id(booking_id)
        if not booking:
            print("Booking not found!")
            return
        
        print(f"Current booking: {booking.attendee.name} - {booking.event.name}")
        print(f"Current tickets: {booking.tickets_booked}")
        
        try:
            new_tickets = int(input("Enter new number of tickets: "))
        except ValueError:
            print("Invalid input! Please enter a valid number.")
            return
        
        success = self.booking_manager.update_booking(booking_id, new_tickets)
        if success:
            print("Booking updated successfully!")
        else:
            print("Failed to update booking.")
    
    def cancel_booking(self):
        print("\n--- Cancel Booking ---")
        try:
            booking_id = int(input("Enter booking ID to cancel: "))
        except ValueError:
            print("Invalid ID! Please enter a number.")
            return
        
        booking = self.booking_manager.get_booking_by_id(booking_id)
        if not booking:
            print("Booking not found!")
            return
        
        print(f"Booking: {booking.attendee.name} - {booking.event.name}")
        confirm = input("Are you sure you want to cancel this booking? (y/N): ").strip().lower()
        if confirm == 'y':
            success = self.booking_manager.cancel_booking(booking_id)
            if success:
                print("Booking cancelled successfully!")
            else:
                print("Failed to cancel booking.")
        else:
            print("Cancellation aborted.")