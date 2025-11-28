# Air Quality Index (AQI) Program
# Office of National Statistics - UK Capital Cities
# Menu-driven program to record and analyse AQI data


# get the starting data for the cities
def setup_initial_data():
    cities_aqi = {
        'London': 45,
        'Edinburgh': 32,
        'Cardiff': 38,
        'Belfast': 29
    }
    return cities_aqi


# show the menu options
def show_menu():
    print("\n--- AQI Data Menu ---")
    print("1. Enter or update city AQI")
    print("2. Display all cities and AQI values")
    print("3. Find and display highest AQI")
    print("4. Sort and display cities by AQI")
    print("5. Search for a city's AQI")
    print("6. Calculate average AQI")
    print("7. Exit program")
    print("---------------------")


# read and check the user's choice
def get_menu_choice():
    choice = input("Enter your choice (1-7): ")
    return choice


# let the user add or update a city AQI value
def enter_city_aqi(cities_aqi):
    city_name = input("Enter city name: ")

    # basic check for AQI number
    valid_input = False
    while not valid_input:
        try:
            aqi_value = int(input("Enter AQI value: "))
            if aqi_value < 0:
                print("AQI can't be negative. Try again.")
            else:
                valid_input = True
        except:
            print("Please enter a valid number.")

    # add or update the city
    cities_aqi[city_name] = aqi_value
    print("Data updated successfully.")


# show all cities and their AQI values
def display_all_cities(cities_aqi):
    if len(cities_aqi) == 0:
        print("No data yet.")
        return

    print("\nCity AQI Data:")
    print("-" * 30)
    for city in cities_aqi:
        print(f"{city}: {cities_aqi[city]}")
    print("-" * 30)


# find the highest AQI value
def find_highest_aqi(cities_aqi):
    if len(cities_aqi) == 0:
        print("No data yet.")
        return

    # go through all cities to find the max
    highest_aqi = 0
    highest_city = ""

    for city in cities_aqi:
        if cities_aqi[city] > highest_aqi:
            highest_aqi = cities_aqi[city]
            highest_city = city

    print(f"\nHighest AQI: {highest_city} with {highest_aqi}")


# sort the cities by AQI and show them
def sort_and_display(cities_aqi):
    if len(cities_aqi) == 0:
        print("No data yet.")
        return

    # put the cities and AQI into a list so we can sort
    city_list = []
    for city in cities_aqi:
        city_list.append([city, cities_aqi[city]])

    # sort by AQI value using a simple loop
    # bubble sort - go through and swap if needed
    for i in range(len(city_list)):
        for j in range(len(city_list) - 1):
            if city_list[j][1] > city_list[j + 1][1]:
                # swap them
                temp = city_list[j]
                city_list[j] = city_list[j + 1]
                city_list[j + 1] = temp

    # show the sorted results
    print("\nCities sorted by AQI (lowest to highest):")
    print("-" * 30)
    for item in city_list:
        print(f"{item[0]}: {item[1]}")
    print("-" * 30)


# search for a specific city's AQI
def search_city_aqi(cities_aqi):
    if len(cities_aqi) == 0:
        print("No data yet.")
        return

    search_name = input("Enter city name to search: ")

    # look for the city
    found = False
    for city in cities_aqi:
        if city == search_name:
            print(f"\n{city}: {cities_aqi[city]}")
            found = True
            break

    if not found:
        print("City not found.")


# work out the average AQI
def calculate_average(cities_aqi):
    if len(cities_aqi) == 0:
        print("No data yet.")
        return

    # add up all the AQI values
    total = 0
    count = 0

    for city in cities_aqi:
        total = total + cities_aqi[city]
        count = count + 1

    # work out the average
    average = total / count

    print(f"\nAverage AQI based on {count} cities: {average:.2f}")


# main program loop
def main():
    # set up the starting cities
    cities_aqi = setup_initial_data()

    print("Welcome to the AQI Data Program")

    # keep going until user picks exit
    running = True
    while running:
        show_menu()
        choice = get_menu_choice()

        if choice == '1':
            enter_city_aqi(cities_aqi)
        elif choice == '2':
            display_all_cities(cities_aqi)
        elif choice == '3':
            find_highest_aqi(cities_aqi)
        elif choice == '4':
            sort_and_display(cities_aqi)
        elif choice == '5':
            search_city_aqi(cities_aqi)
        elif choice == '6':
            calculate_average(cities_aqi)
        elif choice == '7':
            print("Exiting program...")
            running = False
        else:
            print("Invalid choice. Try again.")

    print("Thank you for using the AQI Data Program.")


# run the main program
main()
