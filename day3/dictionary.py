

vehicle = {
    "plate_number": "aaa123",
    "brand": "toyota",
    "model": "innova"
}

print(vehicle["plate_number"])
print(vehicle["brand"])
print(vehicle["model"])
print("=========================")
# updateing value in dictionary
vehicle["brand"] = "mazda"

print(vehicle["plate_number"])
print(vehicle["brand"])
print(vehicle["model"])

print("=========================")
# adding value in dictionary
vehicle["color"] = "fusia"

print(vehicle["plate_number"])
print(vehicle["brand"])
print(vehicle["model"])
print(vehicle["color"])