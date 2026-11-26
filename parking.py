print("====parking fee calculator=====")
vehicle_number = int(input(Enter vehicle number:))
print("\n vehicle types:")
print("1.Two wheeler. Rs-20/hour")
print("2.Four wheeler. Rs-50/hour")
print("3.Heavy vehicle. Rs-100/hour")
choice=int(input(Enter vehicle type (1-3):))
hours=float(input(Enter parking duration in hours:))
if choice == 1:
    vehicle_type = "Two wheeler"
    rate = 20
elif choice = 2:
    vehicle_type = "Four wheeler"
    rate = 50
elif choice = 3:
    vehicle_type = "Heavy vehicle" 
    rate = 100
elif:
    print("Invalid vehicle type")
    exit()

if hours <= 0:
    print("invalid parking duration")
    exit()
total fee = rate*hours
print("\n===== PARKING RECEIPT =====")
print("vehicle number:",vehicle_number)
print("Vehicle Type:", vehicle_type)
print("Parking Duration:", hours, "hours")
print("Total Parking Fee: Rs.", total_fee)
print("===========================")    

