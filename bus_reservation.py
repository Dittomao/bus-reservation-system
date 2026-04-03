import time

class BusReservation:
    def __init__(self, total_seats=20):
        self.total_seats = total_seats
        # Dictionary structure:
        # Key: Seat Number (Integer)
        # Value: Passenger Name (String) or None
        self.seats = {i: None for i in range(1, total_seats + 1)}

    def display_layout(self):
        """Displays the bus seats in a grid format."""
        print("\n" + "="*30)
        print("        BUS LAYOUT")
        print("   [01] = Available")
        print("   [XX] = Booked")
        print("="*30)

        for i in range(1, self.total_seats + 1):
            # Check if seat is booked
            is_booked = self.seats[i] is not None
            status = "[XX]" if is_booked else f"[{i:02d}]"
            
            # Print the seat
            print(status, end=" ")

            # Formatting for 4 seats per row (2 - Aisle - 2)
            if i % 2 == 0 and i % 4 != 0:
                print("   ", end="")  # Aisle space
            
            if i % 4 == 0:
                print()  # New row

        print("="*30 + "\n")

    def book_seat(self):
        """Books a seat using just the passenger name."""
        self.display_layout()
        try:
            seat_num = int(input("Enter Seat Number to Book: "))
            
            if seat_num < 1 or seat_num > self.total_seats:
                print("❌ Invalid seat number!")
                return

            if self.seats[seat_num] is not None:
                print(f"❌ Seat {seat_num} is already booked by {self.seats[seat_num]}.")
            else:
                name = input("Enter Passenger Name: ").strip()
                if name == "":
                    print("❌ Name cannot be empty.")
                    return
                
                self.seats[seat_num] = name
                print(f"✅ Success! Seat {seat_num} booked for {name}.")

        except ValueError:
            print("❌ Invalid input! Please enter a number.")

    def cancel_booking(self):
        """Cancels a booking ONLY if the user provides the correct name."""
        try:
            seat_num = int(input("Enter Seat Number to Cancel: "))

            if seat_num < 1 or seat_num > self.total_seats:
                print("❌ Invalid seat number!")
                return

            if self.seats[seat_num] is None:
                print(f"⚠️ Seat {seat_num} is not currently booked.")
            else:
                # Retrieve the actual owner of the seat
                actual_name = self.seats[seat_num]
                
                print(f"🔒 Security Check: This seat is booked.")
                verify_name = input(f"Enter the name of the passenger to confirm cancellation: ").strip()

                # Verify name (Case insensitive check, e.g., "John" == "john")
                if verify_name.lower() == actual_name.lower():
                    self.seats[seat_num] = None
                    print(f"✅ Verified. Booking for {actual_name} at Seat {seat_num} cancelled.")
                else:
                    print(f"❌ Verification Failed! The name entered does not match the booking.")

        except ValueError:
            print("❌ Invalid input! Please enter a number.")

def main():
    system = BusReservation(total_seats=20)
    
    while True:
        print("--- BUS RESERVATION SYSTEM ---")
        print("1. View Seat Layout")
        print("2. Book a Seat")
        print("3. Cancel a Booking (Name Verification)")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            system.display_layout()
        elif choice == '2':
            system.book_seat()
        elif choice == '3':
            system.cancel_booking()
        elif choice == '4':
            print("Exiting system...")
            break
        else:
            print("❌ Invalid choice, please try again.")
        
        time.sleep(1)

if __name__ == "__main__":
    main()