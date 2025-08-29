from lib.models import Venue, Event, Attendee, Booking
from datetime import datetime

class VenueManager:
    def __init__(self, session):
        self.session = session
    
    def add_venue(self, name, address, capacity, contact_info=None):
        """Add a new venue to the database"""
        try:
            venue = Venue(
                name=name,
                address=address,
                capacity=capacity,
                contact_info=contact_info
            )
            self.session.add(venue)
            self.session.commit()
            return True
        except Exception as e:
            self.session.rollback()
            print(f"Error adding venue: {e}")
            return False
    
    def get_all_venues(self):
        """Get all venues from the database"""
        return self.session.query(Venue).all()
    
    def get_venue_by_id(self, venue_id):
        """Get a venue by ID"""
        return self.session.query(Venue).filter(Venue.id == venue_id).first()
    
    def update_venue(self, venue_id, name, address, capacity, contact_info=None):
        """Update an existing venue"""
        try:
            venue = self.get_venue_by_id(venue_id)
            if venue:
                venue.name = name
                venue.address = address
                venue.capacity = capacity
                venue.contact_info = contact_info
                self.session.commit()
                return True
            return False
        except Exception as e:
            self.session.rollback()
            print(f"Error updating venue: {e}")
            return False
    
    def delete_venue(self, venue_id):
        """Delete a venue"""
        try:
            venue = self.get_venue_by_id(venue_id)
            if venue:
                self.session.delete(venue)
                self.session.commit()
                return True
            return False
        except Exception as e:
            self.session.rollback()
            print(f"Error deleting venue: {e}")
            return False

class EventManager:
    def __init__(self, session):
        self.session = session
    
    def add_event(self, name, description, event_date, price, available_tickets, venue_id):
        """Add a new event to the database"""
        try:
            event = Event(
                name=name,
                description=description,
                event_date=event_date,
                price=price,
                available_tickets=available_tickets,
                venue_id=venue_id
            )
            self.session.add(event)
            self.session.commit()
            return True
        except Exception as e:
            self.session.rollback()
            print(f"Error adding event: {e}")
            return False
    
    def get_all_events(self):
        """Get all events from the database"""
        return self.session.query(Event).all()
    
    def get_event_by_id(self, event_id):
        """Get an event by ID"""
        return self.session.query(Event).filter(Event.id == event_id).first()
    
    def update_event(self, event_id, name, description, event_date, price, available_tickets, venue_id):
        """Update an existing event"""
        try:
            event = self.get_event_by_id(event_id)
            if event:
                event.name = name
                event.description = description
                event.event_date = event_date
                event.price = price
                event.available_tickets = available_tickets
                event.venue_id = venue_id
                self.session.commit()
                return True
            return False
        except Exception as e:
            self.session.rollback()
            print(f"Error updating event: {e}")
            return False
    
    def delete_event(self, event_id):
        """Delete an event"""
        try:
            event = self.get_event_by_id(event_id)
            if event:
                self.session.delete(event)
                self.session.commit()
                return True
            return False
        except Exception as e:
            self.session.rollback()
            print(f"Error deleting event: {e}")
            return False

class AttendeeManager:
    def __init__(self, session):
        self.session = session
    
    def add_attendee(self, name, email, phone=None):
        """Add a new attendee to the database"""
        try:
            attendee = Attendee(
                name=name,
                email=email,
                phone=phone
            )
            self.session.add(attendee)
            self.session.commit()
            return True
        except Exception as e:
            self.session.rollback()
            print(f"Error adding attendee: {e}")
            return False
    
    def get_all_attendees(self):
        """Get all attendees from the database"""
        return self.session.query(Attendee).all()
    
    def get_attendee_by_id(self, attendee_id):
        """Get an attendee by ID"""
        return self.session.query(Attendee).filter(Attendee.id == attendee_id).first()
    
    def get_attendee_by_email(self, email):
        """Get an attendee by email"""
        return self.session.query(Attendee).filter(Attendee.email == email).first()
    
    def update_attendee(self, attendee_id, name, email, phone=None):
        """Update an existing attendee"""
        try:
            attendee = self.get_attendee_by_id(attendee_id)
            if attendee:
                attendee.name = name
                attendee.email = email
                attendee.phone = phone
                self.session.commit()
                return True
            return False
        except Exception as e:
            self.session.rollback()
            print(f"Error updating attendee: {e}")
            return False
    
    def delete_attendee(self, attendee_id):
        """Delete an attendee"""
        try:
            attendee = self.get_attendee_by_id(attendee_id)
            if attendee:
                self.session.delete(attendee)
                self.session.commit()
                return True
            return False
        except Exception as e:
            self.session.rollback()
            print(f"Error deleting attendee: {e}")
            return False

class BookingManager:
    def __init__(self, session):
        self.session = session
    
    def create_booking(self, attendee_id, event_id, tickets_booked):
        """Create a new booking"""
        try:
            # Get the event to calculate total cost and check availability
            event = self.session.query(Event).filter(Event.id == event_id).first()
            if not event:
                print("Event not found!")
                return False
            
            if event.available_tickets < tickets_booked:
                print(f"Not enough tickets available! Only {event.available_tickets} tickets left.")
                return False
            
            total_cost = event.price * tickets_booked
            
            booking = Booking(
                attendee_id=attendee_id,
                event_id=event_id,
                tickets_booked=tickets_booked,
                total_cost=total_cost,
                booking_date=datetime.now()
            )
            
            # Update available tickets
            event.available_tickets -= tickets_booked
            
            self.session.add(booking)
            self.session.commit()
            return True
        except Exception as e:
            self.session.rollback()
            print(f"Error creating booking: {e}")
            return False
    
    def get_all_bookings(self):
        """Get all bookings from the database"""
        return self.session.query(Booking).all()
    
    def get_booking_by_id(self, booking_id):
        """Get a booking by ID"""
        return self.session.query(Booking).filter(Booking.id == booking_id).first()
    
    def get_bookings_by_attendee(self, attendee_id):
        """Get all bookings for a specific attendee"""
        return self.session.query(Booking).filter(Booking.attendee_id == attendee_id).all()
    
    def get_bookings_by_event(self, event_id):
        """Get all bookings for a specific event"""
        return self.session.query(Booking).filter(Booking.event_id == event_id).all()
    
    def cancel_booking(self, booking_id):
        """Cancel a booking"""
        try:
            booking = self.get_booking_by_id(booking_id)
            if not booking:
                print("Booking not found!")
                return False
            
            if booking.status == 'cancelled':
                print("Booking is already cancelled!")
                return False
            
            # Restore tickets to the event
            event = self.session.query(Event).filter(Event.id == booking.event_id).first()
            if event:
                event.available_tickets += booking.tickets_booked
            
            booking.status = 'cancelled'
            self.session.commit()
            return True
        except Exception as e:
            self.session.rollback()
            print(f"Error cancelling booking: {e}")
            return False
    
    def update_booking(self, booking_id, tickets_booked):
        """Update the number of tickets in a booking"""
        try:
            booking = self.get_booking_by_id(booking_id)
            if not booking:
                print("Booking not found!")
                return False
            
            if booking.status == 'cancelled':
                print("Cannot update a cancelled booking!")
                return False
            
            event = self.session.query(Event).filter(Event.id == booking.event_id).first()
            if not event:
                print("Event not found!")
                return False
            
            # Calculate the difference in tickets
            ticket_difference = tickets_booked - booking.tickets_booked
            
            # Check if there are enough tickets available
            if ticket_difference > event.available_tickets:
                print(f"Not enough tickets available! Only {event.available_tickets} additional tickets left.")
                return False
            
            # Update the booking and event
            booking.tickets_booked = tickets_booked
            booking.total_cost = event.price * tickets_booked
            event.available_tickets -= ticket_difference
            
            self.session.commit()
            return True
        except Exception as e:
            self.session.rollback()
            print(f"Error updating booking: {e}")
            return False