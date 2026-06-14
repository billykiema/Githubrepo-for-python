# Example demonstrating zip() with two lists

students = ["Andrew", "Brown", "Caroline"]
scores = [95, 90, 80]

# zip() pairs elements from both lists into tuples
for name, score in zip(students, scores):
    print(name, "scored", score)
