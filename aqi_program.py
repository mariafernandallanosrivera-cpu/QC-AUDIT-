# Menu-Driven AQI Analysis Program for UK Capital Cities

def setup_data():
    # test data to start the program
    cities = {
        "London": 6.5,
        "Cardiff": 5.3,
        "Edinburgh": 4.6,
        "Belfast": 5.0
    }
    return cities

def show_menu():
    # show the main menu options
    print("\n*** AQI Analysis Menu ***")
    print("1. Show all cities and AQI")
    print("2. Add/update city AQI")
    print("3. Find highest AQI")
    print("4. Sort cities by AQI")
    print("5. Search for a city")
    print("6. Calculate average AQI")
    print("7. Exit")

def get_choice():
    # get a choice from the user and check it
    while True:
        choice = input("\nEnter choice (1-7): ")
        if choice in ["1", "2", "3", "4", "5", "6", "7"]:
            return int(choice)
        print("Invalid choice, try again")

def show_all(cities):
    # display all cities and their AQI values
    if len(cities) == 0:
        print("No data")
        return
    print("\nCurrent AQI Data:")
    for city, aqi in cities.items():
        print(f"{city}: {aqi}")

def add_update(cities):
    # add a new city or update an existing city
    print("\nAdd or Update City")
    city = input("City name: ").capitalize()
    while True:
        try:
            aqi = float(input(f"AQI value for {city}: "))
            if aqi >= 0:
                break
            else:
                print("AQI can't be negative")
        except ValueError:
            print("Please enter a number")
    cities[city] = aqi
    print(f"Updated {city} to {aqi}")

def find_highest(cities):
    # find the highest AQI value and show the city or cities
    if len(cities) == 0:
        print("No data")
        return
    highest = max(cities.values())
    print(f"\nHighest AQI: {highest}")
    print("Cities with this value:")
    for city, aqi in cities.items():
        if aqi == highest:
            print(f"  {city}")

def sort_cities(cities):
    # sort the cities by AQI and show them
    if len(cities) == 0:
        print("No data")
        return
    print("\nCities sorted by AQI (low to high):")
    city_list = []
    for city, aqi in cities.items():
        city_list.append([aqi, city])
    city_list.sort()
    for item in city_list:
        aqi = item[0]
        city = item[1]
        print(f"{city}: {aqi}")

def search_city(cities):
    # look up the AQI for one city
    if len(cities) == 0:
        print("No data")
        return
    city = input("\nEnter city name: ").capitalize()
    if city in cities:
        print(f"AQI for {city}: {cities[city]}")
    else:
        print("City not found")

def calc_average(cities):
    # get the average AQI
    if len(cities) == 0:
        print("No data")
        return
    total = 0
    for aqi in cities.values():
        total = total + aqi
    avg = total / len(cities)
    avg = round(avg, 2)
    print(f"\nAverage AQI: {avg}")
    print(f"Based on {len(cities)} cities")

def main():
    # main program loop
    cities = setup_data()
    print("Welcome to the Air Quality Index (AQI) Analysis System")
    print("Office of National Statistics\n")
    while True:
        show_menu()
        choice = get_choice()
        if choice == 1:
            show_all(cities)
        elif choice == 2:
            add_update(cities)
        elif choice == 3:
            find_highest(cities)
        elif choice == 4:
            sort_cities(cities)
        elif choice == 5:
            search_city(cities)
        elif choice == 6:
            calc_average(cities)
        elif choice == 7:
            print("\nExiting program...")
            break
    print("Thank you for using the AQI program.")

# start the program
main()
