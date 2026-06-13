# Creating an original list object
original_list = [10, 20, 30, 40]
print(f"Original list: {original_list}")
print(f"Original list ID: {id(original_list)}")

# Creating a reference (alias) to the same object
alias_list = original_list
print(f"\nAlias list: {alias_list}")
print(f"Alias list ID: {id(alias_list)}")

# Modifying through the alias
alias_list.append(50)
print(f"\nAfter modifying through alias:")
print(f"Original list: {original_list}")
print(f"Alias list: {alias_list}")

# Creating a shallow copy (new object with same values)
copy_list = original_list[:]  # Slicing creates a new list
print(f"\nCopy list: {copy_list}")
print(f"Copy list ID: {id(copy_list)}")

# Modifying the copy
copy_list.append(60)
print(f"\nAfter modifying the copy:")
print(f"Original list: {original_list}")
print(f"Copy list: {copy_list}")
print(f"original_list is copy_list: {original_list is copy_list}")

