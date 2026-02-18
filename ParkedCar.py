#class for parked car
class ParkedCar:
    def __init__(self, make, model, color, license_number, minutes_parked=60):
        self.make=make
        self.model=model
        self.color=color
        self.license_number=license_number
        self._minutes_parked = minutes_parked #private attribute
    
    @property
    def minutes_parked(self):
        return self._minutes_parked
    
    @minutes_parked.setter
    def minutes_parked(self, minutes):
        if minutes>0:
            self._minutes_parked=minutes
        else:
            raise ValueError("minutes gotta be positive")
    
    def __str__(self):
        return f"{self.color} {self.make} {self.model} - {self.license_number}"