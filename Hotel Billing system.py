#Hotel billing system

a= float(input("Enter room charge per day:"))
b =float(input("Enter numer of days:" ))
c = float(input("Enter  food charges:"))
d = float(input("Enter service charge percentage:"))
subtotal = (a*b)+c
service_charge = subtotal * (d/100)
final_bill = subtotal+ service_charge
print("---Invoice details--- ")
print("subtotal:",subtotal)
print("service charge :", service_charge)
print("Final bill:",final_bill)
