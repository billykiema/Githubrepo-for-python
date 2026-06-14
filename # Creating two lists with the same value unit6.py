# Creating two lists with the same values
list_a = [1, 2, 3]
list_b = [1, 2, 3]
list_c = list_a  # This creates an alias/reference to the same object

# Testing equivalence (==) and identity (is)
print(f"list_a == list_b: {list_a == list_b}")  # True - they are equivalent
print(f"list_a is list_b: {list_a is list_b}")  # False - different objects

print(f"list_a == list_c: {list_a == list_c}")  # True - they are equivalent
print(f"list_a is list_c: {list_a is list_c}")  # True - they are identical objects

print(f"Memory address of list_a: {id(list_a)}")
print(f"Memory address of list_b: {id(list_b)}")
print(f"Memory address of list_c: {id(list_c)}")
print("i love git")
print("I love branching and merging")
