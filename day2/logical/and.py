has_license = input("Do you have license (Y/N)?")
age = int(input("what is the age?"))
print((has_license == "Y" or has_license == "y" or has_license == "yes" or has_license == "Yes") and age >=18)