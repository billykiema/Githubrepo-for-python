# Function to invert a dictionary where
# keys are students and values are lists of courses

def invert_dictionary(student_courses):
    inverted_dict = {}  # new dictionary to store course -> students

    # Loop through each student and their list of courses
    for student, courses in student_courses.items():

        # Loop through each course taken by the student
        for course in courses:

            # If the course is not already a key, create a new list
            if course not in inverted_dict:
                inverted_dict[course] = []

            # Add the student to the course list
            inverted_dict[course].append(student)

    return inverted_dict


# Original dictionary (sample input)
students = {
    'Stud1': ['CS1101', 'CS2402', 'CS2001'],
    'Stud2': ['CS2402', 'CS2001', 'CS1102']
}

# Print the original dictionary
print("Original Dictionary:")
print(students)

# Invert the dictionary
courses = invert_dictionary(students)

# Print the inverted dictionary
print("\nInverted Dictionary:")
print(courses)