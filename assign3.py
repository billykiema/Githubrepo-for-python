def wellcome (employee_name):
    "Wellcomes new employee in the organisation"
    ############################################
    print(f"Wellcome,{employee_name}!")
wellcome("John")   #"john" is the value argument
wellcome("Peter")  #peter is the value argument
employee_name = "Henry" # variable argument
wellcome("henry")
wellcome("Da" + "vid" )  # expression argument concates the string values
