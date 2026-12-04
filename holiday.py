# Create list of possible cities
city_list = [
    "chicago",
    "new york city",
    "san francisco",
    "austin"
]

# Dictionary for plane prices
plane_price = {
    "chicago":425,
    "new york city":285,
    "san francisco":850,
    "austin":600
}

# hotel price
hotel_price = 250

# rental car price
rental_price = 125


def hotel_cost(num_nights):  
    """
    Calculate the total cost of the hotel stay.

    Parameters:
    num_nights (int): The number of nights spent at the hotel.

    Returns:
    int: The total hotel cost (nightly rate multiplied by number of nights).
    """   
    return hotel_price*num_nights

# Calculate the cost of the flights
def plane_cost(city_flight):
    """
    Calculate the round-trip flight cost to the chosen city.

    Parameters:
    city_flight (str): The destination city, in lowercase (must be a key in plane_price).

    Returns:
    int: The total round-trip flight cost (one-way price multiplied by 2).
    """
    return plane_price[city_flight]*2

# Calculate the cost of the car rental   
def car_rental(rental_days):
    """
    Calculate the total cost of the car rental.

    Parameters:
    rental_days (int): The number of days the car is rented.

    Returns:
    int: The total rental cost (daily rate multiplied by number of days).
    """
    return rental_price*rental_days

# Calculate the total cost of the holiday
def holiday_cost(num_nights,city_flight,rental_days):
    """
    Calculate the total cost of the holiday.

    Calls hotel_cost(), plane_cost(), and car_rental() and adds the results.

    Parameters:
    num_nights (int): The number of nights spent at the hotel.
    city_flight (str): The destination city, in lowercase.
    rental_days (int): The number of days the car is rented.

    Returns:
    int: The combined cost of the hotel, flights, and car rental.
    """
    return hotel_cost(num_nights) + plane_cost(city_flight) + car_rental(rental_days)

# Get city flight input:
print("\nCities:")
print("1. Chicago")
print("2. New York City")
print("3. San Francisco")
print("4. Austin\n")

city_flight = input("Please enter the name of the city you are flying to: ").strip().lower()

# Guard against invalid city_flight inputs
while city_flight not in city_list:
    city_flight = input("Invalid city. Please enter one from the list: ").strip().lower()

# Get num_nights and rental_days inputs:
num_nights = int(input("Please enter the number of nights you will be staying: "))
rental_days = int(input("Please enter the number of days you will be renting a car: "))

# Print Report
print(f"\n--- {city_flight.title()} ---")
print(f"Hotel Cost: ${hotel_cost(num_nights)}")
print(f"Plane Cost: ${plane_cost(city_flight)}")
print(f"Rental Cost: ${car_rental(rental_days)}")
print(f"Total Cost: ${holiday_cost(num_nights,city_flight,rental_days)}")