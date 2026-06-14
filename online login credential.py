#This code validates a user login credential
user_name = "admin" 
password = "1234"
user_name= str(input("Enter your user_name: "))
password= str(input("Enter your password: "))
credit_score = 720
if user_name == "admin":
    if password == "1234":
        print("Login successful")
    else:
        print("Incorrect password")
else:
    print("Unknown user")
