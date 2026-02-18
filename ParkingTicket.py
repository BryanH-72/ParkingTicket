import math

class ParkingTicket:
    def __init__(self, car, officer, illegal_minutes):
        self.car=car
        self.officer_name=officer.name
        self.badge_number=officer.badge_number
        self.illegal_minutes=illegal_minutes
        self.fine=self.calculate_fine() #calc fine when ticket made
    
    #fine calc: $25 first hour, $10 each extra
    def calculate_fine(self):
        hours = math.ceil(self.illegal_minutes / 60)
        if hours <= 1:
            return 25.00
        else:
            return 25.00 + (hours-1)*10.00
    
    #print the ticket
    def print_ticket(self):
        print("\n" + "="*40)
        print("PARKING TICKET")
        print("="*40)
        print(f"Car: {self.car}")
        print(f"Illegal Minutes: {self.illegal_minutes}")
        print(f"Fine: ${self.fine:.2f}")
        print(f"Officer: {self.officer_name}, Badge: {self.badge_number}")