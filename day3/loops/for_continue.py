





answer = "yEs"

while answer.lower() == "yes" or answer.lower() == "y":
    print("i am looping")
    answer = input("loop again? ")
    if answer == "yEs":
        continue
    print("end of loop")

print("end of program")