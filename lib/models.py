from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, UniqueConstraint
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, validates
from datetime import datetime
import re

Base = declarative_base()

class Venue(Base):
    __tablename__ = 'venues'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    location = Column(String(200), nullable=False)
    capacity = Column(Integer, nullable=False)
    
    
    events = relationship('Event', back_populates='venue')
    
    @validates('capacity')
    def validate_capacity(self, key, capacity):
     if capacity < 0:
         raise ValueError("Capacity must be positive.")
     return capacity
    
    @validates('name')
    def validate_name(self, key, name):
        if not name or len(name.strip()) == 0:
            raise ValueError("Venue name cannot be empty.")
        return name.strip().title()
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'location': self.location,
            'capacity': self.capacity,
        }
    
class Event(Base):
    __tablename__ = 'events'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(150), nullable=False)
    event_type = Column(String(50), default='General')
    event_date = Column(Date, nullable=False)
    start_time = Column(String(10), default='18:00')
    ticket_price = Column(Float, default=10.0)
    venue_id = Column(Integer, ForeignKey('venues.id'), nullable=False)
    
    venue = relationship('Venue', back_populates='events')
    bookings = relationship('Booking', back_populates='event', cascade='all, delete-orphan')

    @validates('name')
    def validate_name(self, key, name):
        if not name or len(name.strip()) == 0:
            raise ValueError("Event name cannot be empty.")
        return name.strip().title()
    
    @validates('event_date')
    def validate_event_date(self, key, event_date):
        try:
            datetime.strptime(event_date, '%Y-%m-%d')
            return event_date
        except ValueError:
            raise ValueError("Event date must be in YYYY-MM-DD format.")
        
    def get_available_spots(self, session):
            booked_spots = session.query().filter_by(event_id=self.id).count()
            return self.venue.capacity - booked_spots
        
    def is_fully_booked(self, session):
        return self.get_available_spots(session) <= 0

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'event_type': self.event_type,
            'event_date': self.event_date.isoformat(),
            'start_time': self.start_time,
            'ticket_price': self.ticket_price,
            'venue_id': self.venue_id,
        }
    
class Attendee(Base):
    __tablename__ = 'attendees'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    phone = Column(String(20))

    bookings = relationship('Booking', back_populates='attendee', cascade='all, delete-orphan')
    
    @validates('email')
    def validate_email(self, key, email):
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(pattern, email):
            raise ValueError("Invalid email format.")
        return email.lower()
    
    @validates('name')
    def validate_name(self, key, name):
        if not name or len(name.strip()) == 0:
            raise ValueError("Attendee name cannot be empty.")
        return name.strip().title()
    
    def get_booking_count(self, session):
        return session.query().filter_by(attendee_id=self.id).count()
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
        }
    
    class Booking(Base):
        __tablename__ = 'bookings'
        
        id = Column(Integer, primary_key=True)
        event_id = Column(Integer, ForeignKey('events.id'), nullable=False)
        attendee_id = Column(Integer, ForeignKey('attendees.id'), nullable=False)
        ticket_type = Column(String(20), default='Regular')
        booking_date = Column(String(50)), default=(datetime.now().date())
        
        event = relationship('Event', back_populates='bookings')
        attendee = relationship('Attendee', back_populates='bookings')
        
        __table_args__ = (UniqueConstraint('event_id', 'attendee_id', name='unique booking'),)

        @validates('ticket_type')
        def validate_ticket_type(self, key, ticket_type):
            valid_types = ['Regular', 'VIP', 'Student']
            if ticket_type not in valid_types:
                return 'Regular'
            return ticket_type
        
        def calculate_total_cost(self):
            base_price = self.event.ticket_price
            if self.ticket_type == 'VIP':
                return base_price * 1.5
            elif self.ticket_type == 'Student':
                return base_price * 0.8
            return base_price
        
        def to_dict(self):
            return {
                'id': self.id,
                'event_id': self.event_id,
                'attendee_id': self.attendee_id,
                'booking_date': self.booking_date.isoformat(),
            }