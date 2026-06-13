# Initial list of 10 employee names
employeeList = [
    "John Smith", "Alice Johnson", "David Lee", "Maria Garcia", "James Wilson",
    "Sophia Miller", "Daniel Brown", "Emma Davis", "Liam Taylor", "Olivia Anderson"
]

#print("Original Employee List:")
print(employeeList)

# Step 1: Split the list into two sublists
subList1 = employeeList[:5]
subList2 = employeeList[5:]

print("\nSubList1:")
print(subList1)

print("\nSubList2:")
print(subList2)

# Step 2: Add new employee "Kriti Brown" to subList2
subList2.append("Kriti Brown")

print("\nSubList2 after adding new employee:")
print(subList2)

# Step 3: Remove the second employee from subList1
removed_employee = subList1.pop(1)

print("\nRemoved employee from SubList1:", removed_employee)
print("Updated SubList1:")
print(subList1)

# Step 4: Merge both lists
mergedList = subList1 + subList2

print("\nMerged Employee List:")
print(mergedList)

# Step 5: Salary list for employees
salaryList = [50000, 52000, 48000, 51000, 49500, 53000, 47000, 55000, 60000, 58000]

print("\nOriginal Salary List:")
print(salaryList)

# Step 6: Give 4% rise to each employee
salaryList = [salary * 1.04 for salary in salaryList]

print("\nUpdated Salary List after 4% raise:")
print(salaryList)

# Step 7: Sort salary list
salaryList.sort()

print("\nSorted Salary List:")
print(salaryList)

# Step 8: Display top 3 salaries
top3 = salaryList[-3:]

print("\nTop 3 Salaries:")
print(top3)
