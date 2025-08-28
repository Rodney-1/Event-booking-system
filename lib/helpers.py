from lib.models import Venue, Event, Attendee, Booking
from datetime import datetime

class VenueManager:
    """Object-oriented class for venue operations"""

    def init(self, session):
        self.session = session

    def add_venue(self):
        """Add new venue with validation"""
        venue_data = self._get_venue_input()
        if not venue_data:
            return

        try:
            venue = Venue(**venue_data)
            self.session.add(venue)
            self.session.commit()
            print(f":white_check_mark: Venue '{venue.name}' added successfully!")
        except Exception as e:
            print(f":x: Error: {e}")
            self.session.rollback()

    def _get_venue_input(self):
        """Get venue input and return as dict (uses dict data structure)"""
        print("\n--- Add New Venue ---")

        name = input("Venue name: ").strip()
        location = input("Location: ").strip()

        try:
            capacity = int(input("Capacity: "))
            hourly_rate = float(input("Hourly rate (default 0): ") or "0")
    
            return {
                'name': name,
                'location': location, 
                'capacity': capacity,
                'hourly_rate': hourly_rate
            }
        except ValueError:
            print("Invalid number format!")
            return None

    def list_venues(self):
        """List all venues using list data structure"""
        venues = self.session.query(Venue).all()
        
        venue_list = [venue.to_dict() for venue in venues]
        
        if not venue_list:
            print("No venues found!")
            return []
            
        print("\n--- All Venues ---")
        for venue_dict in venue_list:
            print(f"ID: {venue_dict['id']} | {venue_dict['name']} | {venue_dict['location']}")
            print(f"   Capacity: {venue_dict['capacity']} | Rate: ${venue_dict['hourly_rate']}")
            
        return venue_list

class EventManager:
    """Object-oriented class for event operations"""

    def __init__(self, session):
        self.session = session
        self.venue_manager = VenueManager()
        self.venue_manager.session = session

    def create_event(self):
        """Create new event"""
        venues = self.venue_manager.list_venues()
        if not venues:
            print("No venues available! Add venues first.")
            return
            
        event_data = self._get_event_input()
        if not event_data:
            return
            
        try:
            event = Event(**event_data) 
            self.session.add(event)
            self.session.commit()
            print(f"Event '{event.name}' created!")
        except Exception as e:
            print(f"Error: {e}")
            self.session.rollback()

    def _get_event_input(self):
        """Get event input as dict (required data structure)"""
        print("\n--- Create New Event ---")
        
        name = input("Event name: ").strip()
        event_type = input("Event type (Concert/Conference/Wedding): ").strip() or 'General'
        event_date = input("Event date (YYYY-MM-DD): ").strip()
        start_time = input("Start time (HH:MM): ").strip() or '09:00'
        
        try:
            ticket_price = float(input("Ticket price: ") or "10")
            venue_id = int(input("Venue ID: "))
            
            venue = self.session.query(Venue).filter(Venue.id == venue_id).first()
            if not venue:
                print("Venue not found!")
                return None
            
            return {
                'name': name,
                'event_type': event_type,
                'event_date': event_date, 
                'start_time': start_time,
                'ticket_price': ticket_price,
                'venue_id': venue_id
            }
        except ValueError:
            print("Invalid input format!")
            return None

    def list_events(self):
        """List all events using list and tuple data structures"""
        events = self.session.query(Event).all()
    
        event_tuples = []
        for event in events:
            available_spots = event.get_available_spots(self.session)
            
            event_tuple = (
                event.id, 
                event.name, 
                event.event_date, 
                event.venue.name,
                available_spots,
                event.venue.capacity
            )
            event_tuples.append(event_tuple)
        
        if not event_tuples:
            print("No events found!")
            return []
            
        print("\n--- All Events ---")
        for event_tuple in event_tuples:
            id, name, date, venue, available, capacity = event_tuple 
            print(f"ID: {id} | {name} | {date}")
            print(f"   Venue: {venue} | Available: {available}/{capacity}")
            
        return event_tuples

class AttendeeManager:
    """Object-oriented class for attendee operations"""

    def __init__(self, session):
        self.session = session

    def register_attendee(self):
        """Register new attendee"""
        attendee_data = self._get_attendee_input()
        if not attendee_data:
            return

        try:
            attendee = Attendee(**attendee_data)  
            self.session.add(attendee)
            self.session.commit()
            print(f":white_check_mark: Attendee '{attendee.name}' registered!")
        except Exception as e:
            print(f":x: Error: {e}")
            self.session.rollback()

    def _get_attendee_input(self):
        """Get attendee input as dict"""
        print("\n--- Register Attendee ---")

        name = input("Full name: ").strip()
        email = input("Email: ").strip()
        phone = input("Phone (optional): ").strip()
        
        
        existing = self.session.query(Attendee).filter(Attendee.email == email).first()
        if existing:
            print("Email already registered!")
            return None
        
        return {
            'name': name,
            'email': email,
            'phone': phone
        }

    def list_attendees(self):
        """List attendees using list of dicts"""
        attendees = self.session.query(Attendee).all()
        
        attendee_list = [attendee.to_dict() for attendee in attendees]
        
        if not attendee_list:
            print("No attendees found!")
            return []
            
        print("\n--- All Attendees ---")
        for attendee_dict in attendee_list:
            booking_count = self.session.query(Booking).filter(
                Booking.attendee_id == attendee_dict['id']
            ).count()
            
            print(f"ID: {attendee_dict['id']} | {attendee_dict['name']}")
            print(f"   Email: {attendee_dict['email']} | Bookings: {booking_count}")
            
        return attendee_list

class BookingManager:
    """Object-oriented class for booking operations"""

    def __init__(self, session):
        self.session = session
        self.event_manager = EventManager(session)
        self.attendee_manager = AttendeeManager(session)

    def create_booking(self):
        """Create new booking with validation"""

        events = self.event_manager.list_events()
        attendees = self.attendee_manager.list_attendees()
        
        if not events or not attendees:
            print("Need both events and attendees to create booking!")
            return
        
        booking_data = self._get_booking_input()
        if not booking_data:
            return
            
        try:
            booking = Booking(**booking_data) 
            self.session.add(booking)
            self.session.commit()
            
            total_cost = booking.calculate_total_cost()
            print(f"Booking confirmed!")
            print(f"   {booking.attendee.name} → {booking.event.name}")
            print(f"   Ticket: {booking.ticket_type} | Cost: ${total_cost:.2f}")
            
        except Exception as e:
            print(f"Error: {e}")
            self.session.rollback()

    def _get_booking_input(self):
        """Get booking input with validation"""
        print("\n--- Create Booking ---")
        
        try:
            event_id = int(input("Event ID: "))
            attendee_id = int(input("Attendee ID: "))
            
            event = self.session.query(Event).filter(Event.id == event_id).first()
            attendee = self.session.query(Attendee).filter(Attendee.id == attendee_id).first()
            
            if not event or not attendee:
                print("Event or attendee not found!")
                return None
            
            if event.is_full(self.session):
                print("Event is full!")
                return None
            
            existing = self.session.query(Booking).filter(
                Booking.event_id == event_id,
                Booking.attendee_id == attendee_id
            ).first()
            
            if existing:
                print("Already booked!")
                return None
            
            ticket_options = ('Regular', 'VIP', 'Student', 'Senior') 
            print(f"Ticket types: {', '.join(ticket_options)}")
            ticket_type = input("Ticket type: ").strip() or 'Regular'
            
            return {
                'event_id': event_id,
                'attendee_id': attendee_id,
                'ticket_type': ticket_type
            }
            
        except ValueError:
            print("Invalid number format!")
            return None

    def list_bookings(self):
        """List all bookings using list and dict structures"""
        bookings = self.session.query(Booking).all()
        
        bookings_by_event = {}
        
        for booking in bookings:
            event_name = booking.event.name
            if event_name not in bookings_by_event:
                bookings_by_event[event_name] = []
            
            booking_info = {
                'attendee_name': booking.attendee.name,
                'ticket_type': booking.ticket_type,
                'cost': booking.calculate_total_cost()
            }
            bookings_by_event[event_name].append(booking_info)
        
        if not bookings_by_event:
            print("No bookings found!")
            return
            
        print("\n--- All Bookings ---")
        for event_name, booking_list in bookings_by_event.items():
            print(f"\n {event_name}:")
            for booking_dict in booking_list:
                print(f"   • {booking_dict['attendee_name']} ({booking_dict['ticket_type']}) - ${booking_dict['cost']:.2f}")
                
        return bookings_by_event


