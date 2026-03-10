from app.models.validators import num_validator, return_to, yes_or_not
from storage import load_data, dump_data, loanding_inline, clear

json_list = load_data()  # Used for save_data and close_program


# ==============================
#     ADD NEW CARS
# ==============================
def add_cars(cars):
    clear()

    while True:
        idx = len(cars) + 1
        print(f"\n--- Adding vehicle #{idx} ---")

        brand = input("→ Enter the brand: ").capitalize()
        model = input("→ Enter the model: ").capitalize()
        year = num_validator(input("→ Enter the year: "))
        miles = num_validator(input("→ Enter the miles: "))
        price = num_validator(input("→ Enter the price: "), float)

        car = {
            "brand": brand,
            "model": model,
            "year": year,
            "miles": miles,
            "price": price
        }

        cars.append(car)

        if yes_or_not("Add another car? y/n: ") == 'n':
            break

    loanding_inline("Returning to main menu")
    return

yes_or_not

# ==============================
#     SHOW CARS
# ==============================
def show_cars(cars):
    clear()
    data_status = 'saved'

    if not cars:
        print("No cars registered yet.")
        loanding_inline("Returning to main menu")
        return

    print("\n--- Available cars ---\n")
    for i, c in enumerate(cars, start=1):
        print(f"{i}. {c['brand']} {c['model']} {c['year']}")
        print(f"→ Miles: {c['miles']:,}")
        print(f"→ Price: ${c['price']:,.2f}\n")

    return_to(data_status, cars)
    return



# ==============================
#     SHOW STATISTICS
# ==============================
def show_stats(cars):
    clear()
    data_status = 'saved'

    if not cars:
        print("No data to show.")
        loanding_inline("Returning to main menu")
        return

    print("\n--- Stock summary ---\n")

    if len(cars) == 1:
        c = cars[0]
        print("Only one car in stock:")
        print("→ {brand} {model} {year} worth ${price:,}\n".format(**c))
        return_to(data_status, cars)
        return

    # Multiple cars
    stock = len(cars)
    most_exp = max(cars, key=lambda c: c["price"])
    cheapest = min(cars, key=lambda c: c["price"])
    total_value = sum(c["price"] for c in cars)
    avg_price = total_value / stock

    print("Most expensive:")
    print("→ {brand} {model} {year} with ${price:,}\n".format(**most_exp))

    print("Cheapest:")
    print("→ {brand} {model} {year} with ${price:,}\n".format(**cheapest))

    print(f"Vehicles in stock: {stock}\n")
    print(f"Total worth: ${total_value:,}\n")
    print(f"Average price: ${avg_price:,.2f}\n")

    return_to(data_status, cars)
    return



# ==============================
#     FILTER CARS
# ==============================
def filter(cars):
    clear()

    if not cars:
        print("!! Please add data first to use this feature.\n")
        loanding_inline("Returning to main menu")
        return

    while True:
        brand = model = year = None  # Reset each loop

        print("-- Filter menu --\n")
        print("1. Search by brand")
        print("2. Search by model")
        print("3. Search by year")
        print("4. Search by brand and model")
        print("5. Return to main menu\n")

        opc = num_validator(input("Enter your option: "))

        if opc == 1:
            brand = input("Enter brand: ").capitalize().strip()
            results = [c for c in cars if c["brand"] == brand]

        elif opc == 2:
            model = input("Enter model: ").capitalize().strip()
            results = [c for c in cars if c["model"] == model]

        elif opc == 3:
            year = num_validator(input("Enter year: "))
            results = [c for c in cars if c["year"] == year]

        elif opc == 4:
            brand = input("Enter brand: ").capitalize().strip()
            model = input("Enter model: ").capitalize().strip()
            results = [c for c in cars if c["brand"] == brand and c["model"] == model]

        else:
            loanding_inline("Returning to main menu")
            return

        loanding_inline("Searching")
        clear()

        if results:
            print("Filtered by:\n")
            if brand: print(f"→ brand: {brand}")
            if model: print(f"→ model: {model}")
            if year: print(f"→ year: {year}")
            print()

            print("--- Results ---\n")
            for i, c in enumerate(results, start=1):
                print(f"{i}. {c['brand']} {c['model']} {c['year']}")
                print(f"→ Miles: {c['miles']:,}")
                print(f"→ Price: ${c['price']:,}\n")

        else:
            print("No results found.\n")

        if yes_or_not("Return to filter menu? y/n: ") == 'n':
            loanding_inline("Returning to main menu")
            return

        clear()



# ==============================
#     SAVE DATA
# ==============================
def save_data(cars):
    clear()

    if not cars or cars == json_list:
        print("No data to save.\n")
        loanding_inline("Returning to main menu")
        return

    dump_data(cars)
    loanding_inline("Saving data")
    print("\nData saved successfully!\n")
    loanding_inline("Returning to main menu")
    return



# ==============================
#     CLOSE PROGRAM
# ==============================
def close_program(cars):
    if not cars or cars == json_list:
        loanding_inline("Closing program")
        exit()

    confirm = yes_or_not("\n! UNSAVED DATA\nSave before exit? y/n: ")

    if confirm == 'y':
        dump_data(cars)

    loanding_inline("Closing program")
    exit()
