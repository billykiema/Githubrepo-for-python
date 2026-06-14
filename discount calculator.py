amount = int(input("Enter your amount: "))
#2amount = 120

if amount >= 200:
    print("20% discount applied")
elif amount >= 100:
    print("10% discount applied")
elif amount >= 50:
    print("5% discount applied")
else:
    print("No discount")

