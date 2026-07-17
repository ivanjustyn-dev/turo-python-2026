



vehicles = [{
    "plate_number": "aaa123",
    "brand": "toyota",
    "model": "innova",
    "driver": {
        "first_name": "juan",
        "last_name": "dela cruz",
        "suffix": "",
        "age" : 30,
        "address": ["sta rosa", "binan"]
    }
},
{
    "plate_number": "bbb456",
    "brand": "mazda",
    "model": "cx90",
    "driver": {
        "first_name": "juan",
        "last_name": "dela cruz",
        "suffix": "jr",
        "age" : 20,
        "address": ["sta rosa", "binan"]
    }
}]
print(vehicles[0]["plate_number"][-1])
print(vehicles[0]["driver"]["last_name"])
print(vehicles[0]["driver"]["age"])
print(vehicles[0]["driver"]["address"][0])