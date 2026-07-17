

import vehicle_utility


vehicle = {
    "brand": "Toyota",
    "year" : 2025,
    "model" : "Innova",
    "odometer": 5000
}


vehicle_utility.display_vehicle(vehicle)
needs_maintenance = vehicle_utility.check_maintenance(vehicle)

if needs_maintenance:
    print("car needs maintenance")
else:
    print("car is good to go")
