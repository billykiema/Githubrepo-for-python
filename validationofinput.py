def project_cost(hours, rate):
    if hours < 0 or rate < 0:
        return "Error: values must be positive"
    return hours * rate

# Tests
print(project_cost(30, 20))
print(project_cost(-7, 20))