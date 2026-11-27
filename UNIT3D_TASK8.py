def student_marks(name, **subjects):
    print("Student Name:", name)

    for subject, marks in subjects.items():
        print(subject, ":", marks)

student_marks("Divya", Python=90, English=85, Maths=95)