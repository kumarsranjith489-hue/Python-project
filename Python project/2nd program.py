# 2. Course Enrollment (Sets)
course_enrollments = {
    1001: {"CS101", "MATH201"},
    1002: {"EC101"},
    1003: set()
}
def enroll_student(sid, course_code):
    if sid in course_enrollments:
        course_enrollments[sid].add(course_code)
    else:
        course_enrollments[sid] = {course_code}

# Enrolling students
enroll_student(1001, "PHY101")
enroll_student(1001, "CS101")   # Duplicate won't be added
print("Course Enrollments:")
for sid, courses in course_enrollments.items():
    print("ID:", sid, "Courses:", courses)
