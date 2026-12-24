print("Car Fault Diagnosis System")

battery = input("Is the battery weak? (yes/no): ")
starting = input("Is the engine starting? (yes/no): ")
fuel = input("Is fuel available? (yes/no): ")

if battery == "yes":
    print("Diagnosis: Battery may be weak")

elif starting == "no" and fuel == "no":
    print("Diagnosis: Fuel may be empty")

elif starting == "no":
    print("Diagnosis: Starting system may have a fault")

else:
    print("Diagnosis: No fault identified by these rules")
