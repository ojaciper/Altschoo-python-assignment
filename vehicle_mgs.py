## Name: Peter Osas
## Student ID: ALT/SOE/025/1246

## Present class Vehicle
class Vehicle:
    def __init__(self,make,model,year):
        self.make = make
        self.model =model
        self.year = year
        self._mileage = 0
           
    def drive(self, distance):
        self._mileage += distance

    def get_info(self):
        return f'''
        Your {self.make} basic info
        Make: {self.make}
        Model: {self.model}
        Year: {self.year} 
    '''
    def __str__(self):
        return f'{self.make}-{self.model}-{self.year}-{self._mileage}'
    
    def get_mileage(self):
        return f'your {self.make} mileage {self._mileage}'
    
    @classmethod
    def from_string(cls,vichle_info):
        make,model,year = vichle_info.split('-')
        return cls(make,model,year)
    
## Car classs inheriting from the prensent class Vehicle
class Car(Vehicle):
    vehicle_type ="Car"
    def __init__(self, make, model, year,fuel_capacity):
        super().__init__(make, model, year)
        self.fuel_capacity = fuel_capacity
    
    def get_info(self):
        return f'''
        Your {self.make} basic info
        Make: {self.make}
        Model: {self.model}
        Year: {self.year}
        Fuel: {self.fuel_capacity} 
    '''

## ElectricScoooter classs inheriting from the prensent class Vehicle
class ElectricScooter(Vehicle):
    def __init__(self, make, model, year, battery_percentage):
        super().__init__(make, model, year)
        self.battery_percentage=battery_percentage
        
    def drive(self, distance):
        ## The battery is reduce by 1% per 10km
        battery_drain = distance/10
        self.battery_percentage -= battery_drain
        
    def get_info(self):
        return f'''
        Your {self.make} basic info
        Make: {self.make}
        Model: {self.model}
        Year: {self.year} 
        Battery: {self.battery_percentage}%
        '''
        
    @staticmethod
    def is_charging_required(battery_level):
        if battery_level < 20:
            return True
        else:
            return False     
        
        
## List of vehicles   
vehicles = [
    Car("Toyota", "Corolla", 2020, 50),
    ElectricScooter("Xiaomi", "M365", 2022, 85),
    Vehicle.from_string("Honda-Civic-2018")
]

## function to display the student info
def student_info():
    print("""
          ================= STUDENT INFO===============
          Name: Peter Osas
          Student ID: ALT/SOE/025/1246
          """)
student_info()

## function to get Vehicles report
def print_vehicle_report(vehicles):
    print("=== VEHICLE REPORT ===")
    for vehicle in vehicles:
        print(vehicle.get_info())

                

for v in vehicles:
    v.drive(400)

print_vehicle_report(vehicles)
