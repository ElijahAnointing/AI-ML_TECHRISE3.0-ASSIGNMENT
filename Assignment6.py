#Exercise 6: Class Attendance Tracker
all_students = {
    "John", "Mary", "David", "Grace", "Peter",
    "Sarah", "Daniel", "Blessing", "Samuel", "Joseph"
}

monday = {
    "John", "Mary", "David", "Grace", "Peter"
}

tuesday = {
    "Mary", "David", "Sarah", "Daniel", "Grace"
}

wednesday = {
    "David", "Grace", "Blessing", "Mary", "Samuel"
}

# Attended all 3 days
all_three = monday & tuesday & wednesday

# Attended at least once
attended = monday | tuesday | wednesday

# Never attended
never_attended = all_students - attended

# Missed at least one day
missed_one_day = all_students - all_three

# Attended exactly one day
only_once = []

for student in all_students:

    count = 0

    if student in monday:
        count += 1

    if student in tuesday:
        count += 1

    if student in wednesday:
        count += 1

    if count == 1:
        only_once.append(student)

print("Attended All Three Days:")
print(all_three)

print("\nMissed At Least One Day:")
print(missed_one_day)

print("\nAttended Only Once:")
print(only_once)

print("\nNever Attended:")
print(never_attended)