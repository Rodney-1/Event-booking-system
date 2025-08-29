from lib.database import create_tables
from lib.cli import EventBookingCLI

def initialize_system():
    """Initialize the system - scripted element"""
    print(":wrench: Initializing Event Booking System...")

    try:
        # Create database tables
        create_tables()
        print("Database initialized successfully!")
        return True
    except Exception as e:
        print(f"Database initialization failed: {e}")
        return False

def main():
    """Main function - separates script from OOP code"""
    


if not initialize_system():
    print("System initialization failed. Exiting...")
    exit()


try:
    cli = EventBookingCLI()  
    cli.run() 
    
except KeyboardInterrupt:
    print("\n\n👋 System interrupted. Goodbye!")
except Exception as e:
    print(f"Application error: {e}")
    print("Please restart the application.")

if __name__ == "__main__":
    main()

