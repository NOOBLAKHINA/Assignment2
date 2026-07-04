bookings = {}
def add_booking(room_no, name, start_time, end_time):

    if room_no not in bookings:
        bookings[room_no] = []

    # Check for conflicts
    for booking in bookings[room_no]:
        existing_name, existing_start, existing_end = booking

        if not (existing_end <= start_time or existing_start >= end_time):
            print("Booking conflict detected!")
            return

    bookings[room_no].append((name, start_time, end_time))
    print("Booking added successfully!")

def display_bookings():

    if not bookings:
        print("No bookings available.")
        return

    print("\nRoom Schedule")

    for room_no, booking_list in bookings.items():

        print(f"\nRoom {room_no}")

        for booking in booking_list:
            name, start, end = booking
            print(f"  {name}: {start} - {end}")

def get_booking(room_no):

    if room_no in bookings:

        print(f"\nBookings for Room {room_no}")

        for booking in bookings[room_no]:
            print(booking)

    else:
        print("No bookings found.")

def main():
    while True:
        print("\nBooking System")
        print("1. Add Booking")
        print("2. Display Bookings")
        print("3. Get Booking by Room Number")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            room_no = int(input("Enter room number: "))
            name = input("Enter name: ")
            start_time = input("Enter start time (HH:MM): ")
            end_time = input("Enter end time (HH:MM): ")
            add_booking(room_no, name, start_time, end_time)
        elif choice == '2':
            display_bookings()
        elif choice == '3':
            room_no = int(input("Enter room number: "))
            get_booking(room_no)
        elif choice == '4':
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":  
    main()