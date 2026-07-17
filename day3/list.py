




#before

vehicle1 = "abc123"
vehicle2 = "ddd444"
vehicle3 = "eee555"

#list

vehicles = ["abc123","ddd444","eee555","fff666"]

# to access a value in the list use square brackets
print(vehicles[0])
print(vehicles[1])
print(vehicles[2])
print(vehicles[3])
print("-------------------")
vehicles[1] = "hhh123"
print(vehicles[1])
print("----------------------")
vehicles.append("xxx333")
print(vehicles[4])
print(len(vehicles))
print("----------------------")
vehicles.remove("abc123")
print(len(vehicles))