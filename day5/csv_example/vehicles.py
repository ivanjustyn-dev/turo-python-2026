


vehicles = []

with open("C:/Users/ivan-pc/Desktop/python/day5/csv_example/vehicles.csv","r") as file:
    lines = file.readlines()
    columns = lines[0].removesuffix("\n").split(",")

    print(columns)
    lines.pop(0)
    for line in lines:
        withoutnewline = line.removesuffix("\n")
        splitedvalues = withoutnewline.split(",")
        vehicle = {}
        for i, column in enumerate(columns):
            vehicle[column] = splitedvalues[i]
        vehicles.append(vehicle)

print(vehicles)
for vehicle in vehicles:
    for key in vehicle:
        print(vehicle[key])
