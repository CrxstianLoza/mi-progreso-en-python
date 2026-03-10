from .models.car_manager import CarManager
from .models.storage import load_from_json, clear, save_to_json, loanding_inline
from .models.car import Car
from .models.validators import num_validator, return_to, yes_or_not

class App:
    def __init__(self):
        self.manager = CarManager()
        self.load_data()
    
    def load_data(self):
        cars = load_from_json()
        for c in cars:
            self.manager.add_car(c)

        self.manager.take_snapshot()
            
    def run(self):
        while True:
            clear()
            print("-- MAIN MENU --")
            print("1. Add car")
            print("2. Show cars")
            print("3. Filter")
            print("4. Stadistics")
            print("5. Save data")
            print("6. Exit\n")
            
            opc = num_validator("Choise: ")
            clear()

            if opc == 1:
                self.add_car()
            elif opc == 2:
                self.show_cars()
            elif opc == 3:
                self.filter_menu()
            elif opc == 4:
                self.stadistics()
            elif opc == 5:
                self.save_data()
            elif opc == 6:
                self.exit_()

    def add_car(self):        
        while True:
            print("-- ADD CAR --\n")     
            brand = input("Brand: ").capitalize()
            model = input("Model: ").capitalize()
            year = num_validator("Year: ")
            miles = num_validator("Miles: ")
            price = num_validator("Price: ")

            car = Car(brand, model, year, miles, price)
            self.manager.add_car(car)
            print("Car added!\n")
            
            opc = yes_or_not("Add more cars? y/n: ")
            if opc == 'n':
                return_to(self.manager)
            clear()
            break
        
    def show_cars(self):
        if not self.manager.cars:
            print("No cars to show.")
            return_to(self.manager)
            return
              
        cars = self.manager.get_all()

        print("-- SHOW CARS --")
        for car in cars:
            print(f"\n{car}")
        
        print("---------------")
        return_to(self.manager)
        return
    
    def filter_menu(self):
        if not self.manager.cars:
            print("No cars to filter.")
            return_to(self.manager)
            return

        while True:
            print("-- FILTER MENU --")
            print("1. By brand")
            print("2. By model")
            print("3. By year")
            print("4. Exit\n")
            
            opc = num_validator("Choise: ")

            if opc == 1:
                parameter = input("\nEnter the brand: ").capitalize().strip()
                filtered = self.manager.filter_by_brand(parameter)

            elif opc == 2:
                parameter = input("\nEnter the model: ").capitalize().strip()
                filtered = self.manager.filter_by_model(parameter)

            elif opc == 3:
                parameter = num_validator("\nEnter the year: ")
                filtered = self.manager.filter_by_year(parameter)

            elif opc == 4:
                return
            
            clear()
            if not filtered:
                print(f"No results found for <<{parameter}>>.")
            else:
                print(f"-- RESULTS FOR --\n   <<{parameter}>> ")
                for c in filtered:
                    print(f"\n{c}")
                print("---------------")

            opc = yes_or_not("\n→ Return to filter menu? y/n: ")
            if opc == 'n':
                return_to(self.manager)
                return
            continue
    
    def stadistics(self):
        if not self.manager.cars:
            print("No cars to show.")
            return_to(self.manager)
            return
        
        print("-- STADISTICS --\n")
        print(f"Most expensive car: {self.manager.most_expensive()}\n")
        print(f"Cheapest car: {self.manager.cheapest()}\n")
        print(f"Total worth: ${self.manager.total_price():,.0f}\n")
        print(f"The average price is: ${self.manager.avg():,.0f}")
        print("----------------")

        return_to(self.manager)
        return

    def save_data(self):
        if not self.manager.cars:
            print("No data to save.")
            return_to(self.manager)
            return

        if not self.manager.has_changes():
            print("No new changes to save.")
            return_to(self.manager)
            return

        save_to_json(self.manager.cars)
        self.manager.update_snapshot()
        print("Data saved succesfully!")
        return_to(self.manager)

    def exit_(self):
        self.manager.saved_ornot()
        loanding_inline("Good bye!")
        exit()
