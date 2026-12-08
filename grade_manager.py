
# Student Grade Manager

# Function to calculate student grade
def calculate_grade(marks):

    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    elif marks >= 50:
        return "E"
    else:
        return "F"


# Main program
students = []

try:
    total_students = int(input("Enter number of students: "))

    if total_students <= 0:
        print("Please enter at least one student.")

    else:
        # Collect student details
        for i in range(total_students):

            print(f"\nEnter details for Student {i + 1}")

            name = input("Enter student name: ").strip()

            if not name:
                raise ValueError("Student name cannot be empty.")

            marks = float(input("Enter student marks: "))

            if marks < 0 or marks > 100:
                raise ValueError("Marks must be between 0 and 100.")

            grade = calculate_grade(marks)

            # Store student details
            student = {
                "name": name,
                "marks": marks,
                "grade": grade
            }

            students.append(student)

        # Calculate average, highest and lowest
        if students:

            marks_list = [s["marks"] for s in students]

            average = sum(marks_list) / len(marks_list)
            highest = max(marks_list)
            lowest = min(marks_list)

            # Display final results
            print("\n========== FINAL OUTPUT ==========")

            print(f"{'Name':<15}{'Mark':<10}{'Grade'}")

            for student in students:
                print(
                    f"{student['name']:<15}"
                    f"{student['marks']:<10g}"
                    f"{student['grade']}"
                )

            print("----------------------------------")
            print(f"Average: {average:.1f}")
            print(f"Highest: {highest:g}")
            print(f"Lowest:  {lowest:g}")

except ValueError as error:
    print("Invalid input:", error)
