from lib.database import get_session, create_tables
from lib.helpers import VenueManager, EventManager, AttendeeManager, BookingManager

class EventBookingCLI:

    def init(self):

    
     self.session = get_session()
    
    self.venue_manager = VenueManager(self.session)
    self.event_manager = EventManager(self.session)
    self.attendee_manager = AttendeeManager(self.session)
    self.booking_manager = BookingManager(self.session)
    
    self.menu_options = {
        '1': ('Add Venue', self.venue_manager.add_venue),
        '2': ('View Venues', self.venue_manager.list_venues),
        '3': ('Create Event', self.event_manager.create_event),
        '4': ('View Events', self.event_manager.list_events),
        '5': ('Register Attendee', self.attendee_manager.register_attendee),
        '6': ('View Attendees', self.attendee_manager.list_attendees),
        '7': ('Book Ticket', self.booking_manager.create_booking),
        '8': ('View Bookings', self.booking_manager.list_bookings),
        '9': ('Reports', self.show_reports),
        '10': ('Exit', self.exit_app)
    }

def run(self):
    print("\n Welcome to Event Booking System! ")
    
    while True:
        self.show_menu()
        choice = input("\nEnter choice (1-10): ").strip()
        
        if choice in self.menu_options:
            option_name, option_function = self.menu_options[choice]
            
            if choice == '10': 
                option_function()
                break
            else:
                try:
                    option_function()
                except Exception as e:
                    print(f" Error: {e}")
        else:
            print(" Invalid choice! Please choose 1-10.")
            
        if choice != '10':
            input("\nPress Enter to continue...")

def show_menu(self):
    """Display menu"""
    print("\n" + "="*50)
    print(" MAIN MENU")
    print("="*50)
    
    menu_items = [(key, value[0]) for key, value in self.menu_options.items()]
    
    for choice_num, description in menu_items:
        print(f"{choice_num}. {description}")

def show_reports(self):
    """Show reports using various data structures"""
    print("\n---  REPORTS ---")

    venue_count, event_count, attendee_count, booking_count = (
        self.session.query(Venue).count(),
        self.session.query(Event).count(), 
        self.session.query(Attendee).count(),
        self.session.query(Booking).count()
    )
    
    stats = {
        'venues': venue_count,
        'events': event_count,
        'attendees': attendee_count,
        'bookings': booking_count
    }
    
    print(f" Venues: {stats['venues']}")
    print(f" Events: {stats['events']}")
    print(f" Attendees: {stats['attendees']}")
    print(f" Bookings: {stats['bookings']}")
    
    self._show_popular_venues()

def _show_popular_venues(self):
    """Show popular venues"""
    venues = self.session.query(Venue).all()
    
    venue_usage = {}
    for venue in venues:
        event_count = venue.get_utilization_rate(self.session)
        venue_usage[venue.name] = event_count
    
    if venue_usage:
        print("\n Most Popular Venues:")
        sorted_venues = sorted(venue_usage.items(), key=lambda x: x[1], reverse=True)
        
        for venue_name, event_count in sorted_venues[:3]:
            print(f"   • {venue_name}: {event_count} events")

def validate_user_input(self, user_input, valid_options):
    """Validate user input against list of valid options"""
    valid_list = list(valid_options)
    return user_input.strip() in valid_list

def exit_app(self):
    """Clean exit"""
    self.session.close()
    print("\n Thanks for using Event Booking System!")
