# Student Grade Calculator
# Week 2 - Python Decisions & Loops

def calculate_grade(marks):
    if marks >= 90:
        return "A", "Excellent work! 🌟 Keep shining!"
    elif marks >= 80:
        return "B", "Very Good! 👍 Keep it up!"
    elif marks >= 70:
        return "C", "Good effort! 😊 You can do even better!"
    elif marks >= 60:
        return "D", "Fair attempt 🙂 Keep practicing!"
    else:
        return "F", "Don't give up 💪 Every failure is a lesson!"

def get_valid_marks():
    while True:
        try:
            marks = int(input("Enter marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("❌ Marks must be between 0 and 100.")
        except ValueError:
            print("❌ Please enter a valid number.")

print("📘 Student Grade Calculator\n")

student_name = input("Enter student name: ")
marks = get_valid_marks()

grade, message = calculate_grade(marks)

print("\n📊 RESULT FOR", student_name.upper())
print(f"Marks : {marks}/100")
print(f"Grade : {grade}")
print(f"Message : {message}")
