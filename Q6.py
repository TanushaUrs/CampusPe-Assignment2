
# Q6: GRADE CALCULATOR


def grade_calculator():

    try:
        # Step 1: Take marks for 5 subjects
        marks = []
        for i in range(1, 6):
            subject_mark = float(input(f"Enter marks for subject {i}: "))
            marks.append(subject_mark)

        # Step 2: Calculate total and percentage
        total_marks = sum(marks)
        percentage = total_marks / 5

        # Step 3: Determine grade
        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 50:
            grade = "D"
        else:
            grade = "F"

        # Step 4: Check pass or fail
        result = "Pass" if all(mark >= 40 for mark in marks) else "Fail"

        # Step 5: Display result
        print("Total marks:", total_marks)
        print("Percentage:", percentage)
        print("Grade:", grade)
        print("Result:", result)

    except:
        print("Invalid input! Enter numeric marks.")

grade_calculator()