# 1. Student Identity (Tuples & Dictionaries)
student_registry = {
    1001: ("Rahul", "Computer Science", 2027),
    1002: ("Ananya", "Electronics", 2026),
    1003: ("Vikram", "Mechanical", 2028)
}
print("Student Registry:")
for sid, details in student_registry.items():
    print("ID:", sid, "Details:", details)
