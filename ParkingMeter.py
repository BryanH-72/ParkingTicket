#parking meter class
class ParkingMeter:
    def __init__(self, minutes_purchased=60):
        self._minutes_purchased = minutes_purchased #private
    
    @property
    def minutes_purchased(self):
        return self._minutes_purchased
    
    @minutes_purchased.setter
    def minutes_purchased(self, minutes):
        if minutes>0:
            self._minutes_purchased=minutes
        else:
            raise ValueError("cant have negative time")