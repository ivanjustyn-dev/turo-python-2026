
print_diamond = True

while print_diamond:
    rows = int(input("size of the diamond?"))

    for x in range(rows):
        print((" " * (rows-x)) + (" *" * x))
    for x in range(rows+1):
        y = rows - x
        print((" " * (rows-y)) + (" *" * y))
    
    answer = input("Print more diamond? [y/n]")
    print_diamond = answer == "y"