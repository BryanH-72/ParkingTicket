from ParkingTicket import ParkingTicket

class PoliceOfficer:
    def __init__(self, name, badge_number):
        self.name=name
        self.badge_number=badge_number
    
    #checks if car is illegally parked
    def inspect_car(self, car, meter):
        if car.minutes_parked > meter.minutes_purchased:
            illegal = car.minutes_parked - meter.minutes_purchased
            return ParkingTicket(car, self, illegal) #issue ticket
        return None #no ticket