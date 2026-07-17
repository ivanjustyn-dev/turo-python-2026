

denominations = [1000, 500, 200, 100, 50, 20, 10, 5, 1]



answer = "yes"
while answer == "yes":
    value = int(input("Give me your money amount?: "))
    for denom in denominations:
        print(str(denom) + " = " + str(value // denom))
        value = value % denom
    answer = input("Continue?")


