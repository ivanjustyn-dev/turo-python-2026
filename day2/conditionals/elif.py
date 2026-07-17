

grade = int(input("What is your grade? [1-100]: "))


if grade > 100 or grade <= 0:
    print("Invalid grade")
elif grade >= 90:
    print("Your grade is A")
elif grade >= 80 and grade <= 89:
    print("Your grade is B")
elif grade >= 75 and grade <= 79:
    print("Your grade is C")
else:
    print("Your grade is F")