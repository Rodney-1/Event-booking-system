from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float, Text, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class Venue(Base):
    __tablename__ = 'venues'  # This was missing!
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    address = Column(String(200), nullable=False)
    capacity = Column(Integer, nullable=False)
    contact_info = Column(String(100))
    
    # Relationship to events
    events = relationship("Event", back_populates="venue")

class Attendee(Base):
    __tablename__ = 'attendees'  # Changed to match class name
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    phone = Column(String(20))
    
    # Relationship to bookings
    bookings = relationship("Booking", back_populates="attendee")

class Event(Base):
    __tablename__ = 'events'  # This was missing!
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    event_date = Column(DateTime, nullable=False)
    price = Column(Float, nullable=False)
    available_tickets = Column(Integer, nullable=False)
    venue_id = Column(Integer, ForeignKey('venues.id'), nullable=False)
    
    # Relationships
    venue = relationship("Venue", back_populates="events")
    bookings = relationship("Booking", back_populates="event")

class Booking(Base):
    __tablename__ = 'bookings'  # This was missing!
    
    id = Column(Integer, primary_key=True)
    attendee_id = Column(Integer, ForeignKey('attendees.id'), nullable=False)  # Changed to attendee_id
    event_id = Column(Integer, ForeignKey('events.id'), nullable=False)
    tickets_booked = Column(Integer, nullable=False)
    booking_date = Column(DateTime, default=datetime.now)
    total_cost = Column(Float, nullable=False)
    status = Column(String(20), default='confirmed')  # confirmed, cancelled, pending
    
    # Relationships
    attendee = relationship("Attendee", back_populates="bookings")  # Changed to attendee
    event = relationship("Event", back_populates="bookings")