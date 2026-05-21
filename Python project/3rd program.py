# 3. Grade Tracking (Lists of Tuples)
grade_books = {
    1001: [("CS101", 85), ("MATH201", 90)],
    1002: [("EC101", 88)],
    1003: [("ME101", 75), ("PHY101", 80)]
}
print("Grade Books:")
for sid, grades in grade_books.items():
    print("ID:", sid)
    for record in grades:
        print(record)
