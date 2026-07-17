odometer = int(input("What is the odometer?"))




if odometer >=50000:
    print("Maintenance Required")
    print("Pogi mo ivan")
    job_order_available = input(" job order available?")
    if job_order_available == "Y":
        print("pagawa mo na!")
    else:
        print("Wala pang job order")
        supervisor_available = input("super visor available?")
        if supervisor_available == "Y":
            print("Create Job Order")
            print("Gandang lalake mo ivan")
        else:
            print("Nako walang gagawa ng job order, di magagawa yan.")
else:
    print("All good. Paandarin mo lang")