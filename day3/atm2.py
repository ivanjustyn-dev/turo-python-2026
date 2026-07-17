
amount = 35798
denominations = [1000,500,200,100,50,20,10,5,1]

print("Amount is :" + str(amount))
for denomination in denominations:
    denom_per_amount = amount // denomination
    print(str(denomination) + " - " + str(denom_per_amount))
    amount = amount % denomination