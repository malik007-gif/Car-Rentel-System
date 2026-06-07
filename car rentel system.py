# Class 1: Car
# Class Attribute: company_name = "Ali Rentals"
# __init__: model, brand, rent_per_day, available
# total_rent(days): rent calculate karo
# is_available(): True/False
# info(): sab print karo
# Static Method: contact() → "0300-1234567"

class Car:
    company_name = "Ali Rentals"

    def __init__(self,model,brand,rent_per_day,available):
        self.model = model
        self.brand = brand
        self.rent_per_day = rent_per_day
        self.available = available


    def total_rent(self,days):
        total_rent = self.rent_per_day * days
        return total_rent
    
    def is_available(self):
        if self.available.lower() == "available":
            return True
        else:
            return False
        
    def info(self):
        return f"Brand : {self.brand}\nModel : {self.model}\nRent : {self.rent_per_day}\nStatus : {self.available}"
    @staticmethod
    def contact():
        return "0306-7252389"







# Class 2: RentalShop
# __init__: city, cars=[]
# add_car(car): car add karo
# show_cars(): lambda sort rent se
# available_cars(): available=True wale
#                   (Comprehension!)
# expensive_cars(): rent>5000 wale
# save_report(): file mein save
# summary(): poori report


class RentalShop:
    
    def __init__(self,city):
        self.city = city
        self.cars = []


    def add_car(self,car):
        self.cars.append(car)

    def show_cars(self):
        car_lis = sorted(self.cars,key=lambda c: c.rent_per_day)
        return car_lis
    
    def available_cars(self):
        avail_cars = [car.info() for car in self.cars if car.is_available()]
        return avail_cars
    
    def expensive_cars(self):
        E_cars = [car.model for car in self.cars if car.rent_per_day > 5000]
        return E_cars

    def save_report(self):
        with open("cars_details.txt","w") as file:
            for car in self.cars:
                file.write(car.info() + "\n")


    def summary(self):
        print("━━━━━━━━━━━━━━━━━━━━━")
        print(Car.company_name)
        print("━━━━━━━━━━━━━━━━━━━━━")
        print(f"Contact : {Car.contact()}")
        for car in self.cars:
            print(car.info())
        print("━━━━━━━━━━━━━━━━━━━━━")
        print(f"Available_Cars : {self.available_cars()}")
        print(f"Expensive_Cars : {self.expensive_cars()}")
        print("━━━━━━━━━━━━━━━━━━━━━")
        print(f"Total_rent : {car.total_rent(5)}")
        print("━━━━━━━━━━━━━━━━━━━━━")
        print(f"Report Saved {self.save_report()}")

    


c1 = Car(2022,"Honda",5000,"Available")
c2 = Car(2023,"Toyota",4000,"Available")
c3 = Car(2026,"Kia",7000,"Not Available")


R_shop = RentalShop("Pakpattan")
R_shop.add_car(c1)
R_shop.add_car(c2)
R_shop.add_car(c3)

R_shop.summary()