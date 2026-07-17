


vehicles = [
    {
        "plate_number": "aaa123",
        "brand": "toyota",
        "model": "innova"
    },
    {
        "plate_number": "bbb222",
        "brand": "mazda",
        "model": "cx"
    },
    {
        "plate_number": "ccc333",
        "brand": "toyota",
        "model": "yaris"
    }
]

for vehicle in vehicles:
    print(vehicle["plate_number"])
    print(vehicle["brand"])
    print(vehicle["model"])
    print("------------------------------")

for vehicle in vehicles:
    if vehicle["brand"] == "mazda":
        vehicle["model"] = "suv"
    else:
        vehicle["model"] = "crossover"

for vehicle in vehicles:
    print(vehicle["plate_number"])
    print(vehicle["brand"])
    print(vehicle["model"])
    print("------------------------------")
print("================================")
vehicles.append({
    "plate_number": "ddd444",
    "brand": "suzuki",
    "model": "jimney"
})

for vehicle in vehicles:
    print(vehicle["plate_number"])
    print(vehicle["brand"])
    print(vehicle["model"])
    print("------------------------------")