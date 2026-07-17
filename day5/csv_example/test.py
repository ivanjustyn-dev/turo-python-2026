import json

data = {}
with open("C:/Users/ivan-pc/Desktop/python/day5/csv_example/test.json") as file:
    data = json.load(file)


print(data["name"])
print(data["age"])
print(data["email_addresses"][0])