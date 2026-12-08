name = input("What is your name?: ")
student_id = int(input("Enter your student ID: "))
bus_stop = input("Enter your bus stop location: ")
distance = float(input("How many km to your bus stop: "))
time = float(input("Enter the time of day (based on 24 hours format hhmm, e.g., 1530): "))

base_fare = 3
price_per_km = 8
peaktime_price = 14

# Extract hours and minutes from the hhmm format for validation
hour = time // 100
minutes = time % 100

# Check if distance is non-negative, and time is a valid 24-hour value (0000 to 2359)
is_valid_time = (0 <= time <= 2359) and (0 <= hour <= 23) and (0 <= minutes <= 59)

if distance >= 0 and is_valid_time:
    total = (base_fare + (distance * price_per_km)) * (0.2)
    if 1500 <= time <= 1800:
        high = (total + peaktime_price)
        print("Hello", name)
        print("Your trip to", bus_stop, "cost GHC,", high)
    else:
        print("Hello,", name)
        print("Your trip to", bus_stop, "cost GHC", total)
else:
    print(name, "You seem to have entered an invalid distance or time. Please enter a valid 24-hour time between 0000 and 2359!")
