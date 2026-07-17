

def check_maintenance(odometer):
    return odometer >= 5000

if check_maintenance(5000):
    print("need maintenance")
else:
    print("no maintenance needed yet")