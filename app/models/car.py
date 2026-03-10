class Car:
    def __init__(self, brand, model, year, miles, price):
        self.brand = brand
        self.model = model
        self.year = year
        self.miles = miles
        self.price = price

    def __str__(self):
        return f"{self.brand} {self.model} {self.year} - ${self.price:,}"
    
    def to_dict(self):
        return {
            "brand": self.brand,
            "model": self.model,
            "year": self.year,
            "miles": self.miles,
            "price": self.price
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["brand"],
            data["model"],
            data["year"],
            data["miles"],
            data["price"]
        )
