from lib.database import create_tables
from lib.cli import EventBookingCLI

def main():
    # Create database tables if they don't exist
    create_tables()
    
    # Start the CLI application
    cli = EventBookingCLI()
    cli.main_menu()

if __name__ == "__main__":
    main()