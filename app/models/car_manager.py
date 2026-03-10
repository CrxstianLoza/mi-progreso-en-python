from .storage import save_to_json
from .validators import yes_or_not

class CarManager:

    def __init__(self):
        self.cars = []
        self.original_data = []

    def add_car(self, car):
        self.cars.append(car)
    
    def take_snapshot(self):
        self.original_data = [car.to_dict() for car in self.cars]

    def has_changes(self):
        current = [car.to_dict() for car in self.cars]
        return current != self.original_data

    def update_snapshot(self):
        self.take_snapshot()
        
    def get_all(self):
        return self.cars
    
    def filter_by_brand(self, brand):
        return [c for c in self.cars if c.brand == brand]
    
    def filter_by_model(self, model):
        return [c for c in self.cars if c.model == model]
    
    def filter_by_year(self, year):
        return [c for c in self.cars if c.year == year]
    
    def most_expensive(self):
        if not self.cars:
            return None
        return max(self.cars, key=lambda c: c.price)
    
    def cheapest(self):
        if not self.cars:
            return None   
        return min(self.cars, key=lambda c: c.price)
    
    def total_price(self):
        return sum(c.price for c in self.cars)
    
    def avg(self):
        if not self.cars:
            return 0
        return (sum(c.price for c in self.cars) / len(self.cars))
    
    def saved_ornot(self):
        if self.has_changes():
            confirm = yes_or_not("\nData unsaved!, would you like to save it? y/n: ")
            if confirm == 'y':
                print("Data saved succesfully!\n")
                save_to_json(self.cars)
                self.update_snapshot()
        return