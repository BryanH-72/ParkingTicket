from ParkedCar import ParkedCar
from ParkingMeter import ParkingMeter
from PoliceOfficer import PoliceOfficer

#main function to run/test everything
def main():
    print("PARKING TICKETS")
    print("-" * 40)
    
    #legally parked car
    print("\nLegally Parked")
    car1 = ParkedCar("Toyota", "Camry", "Red", "XYZ123", 30) #30 min parked
    meter1 = ParkingMeter(40) #bought 40 min
    officer1 = PoliceOfficer("John Doe", "5678")
    
    ticket = officer1.inspect_car(car1, meter1)
    if not ticket:
        print("No ticket issued - car parked legally") #should be legal
    
    #illegal but under an hour over
    print("\nIllegal (under 1 hour over)")
    car2 = ParkedCar("Honda", "Accord", "Blue", "ABC987", 70) #70 min
    meter2 = ParkingMeter(60) #only bought 60
    officer2 = PoliceOfficer("Jane Smith", "1234")
    
    ticket = officer2.inspect_car(car2, meter2)
    ticket.print_ticket() #should print ticket
    
    #illegal multiple hours
    print("\nIllegal (multiple hours over)")
    car3 = ParkedCar("Ford", "Mustang", "Black", "LMN456", 190) #190 min
    meter3 = ParkingMeter(60)
    officer3 = PoliceOfficer("James Brown", "4321")
    
    ticket = officer3.inspect_car(car3, meter3)
    ticket.print_ticket() #ticket time
    
    #multiple cars in lot
    print("\nMultiple Cars in Lot")
    officer4 = PoliceOfficer("Sarah Green", "9999")
    
    #list of cars
    cars = [
        ParkedCar("Nissan", "Altima", "White", "JKL321", 60),
        ParkedCar("Chevy", "Malibu", "Silver", "QWE789", 80),
        ParkedCar("BMW", "X5", "Black", "BMW999", 500),
        ParkedCar("Mazda", "3", "Blue", "MAZ321", 45)
    ]
    
    #meters for each car
    meters = [
        ParkingMeter(60),  #legal
        ParkingMeter(60),  #illegal
        ParkingMeter(60),  #very illegal
        ParkingMeter(60)   #legal
    ]
    
    #check each car
    for i in range(len(cars)):
        print(f"\nCar {i+1}: {cars[i]}")
        ticket = officer4.inspect_car(cars[i], meters[i])
        if ticket:
            print(f"ILLEGAL - Fine: ${ticket.fine:.2f}")
        else:
            print("Legal - No ticket") 

if __name__ == "__main__":
    main()