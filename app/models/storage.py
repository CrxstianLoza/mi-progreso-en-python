import os
import json
import time
from .car import Car

FILE = "cars_stock.json"

def save_to_json(cars):
    with open(FILE, "w") as f:
        data = [car.to_dict() for car in cars]
        json.dump(data, f, indent=4)

def load_from_json():
    try:
        with open(FILE, "r") as f:
            data = json.load(f)
            return [Car.from_dict(item) for item in data]
    except FileNotFoundError:
        return []

def clear():   
    os.system('cls' if os.name == 'nt' else 'clear') 

def loanding_inline(message):
    for _ in range(2):
        for dots in ["", ".", "..", "..."]:
            print(f"\r{message}{dots}", end="", flush=True)
            time.sleep(0.2)