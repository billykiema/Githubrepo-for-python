#income = 50000
income= int(input("Enter the income: "))
credit_score= int(input("Enter the credit_score: "))
credit_score = 720

if income >= 30000:
    if credit_score >= 700:
        print("Loan approved")
    else:
        print("Loan denied: low credit score")
else:
    print("Loan denied: insufficient income")
