def calculate_grade(marks):
    if marks >= 90:
        return "A", "Excellent! Outstanding performance! 🌟"
    elif marks >= 80:
        return "B", "Very Good! Keep it up! 👍"
    elif marks >= 70:
        return "C", "Good job! You can do even better! 😊"
    elif marks >= 60:
        return "D", "Not bad! Work harder and improve! 💪"
    else:
        return "F", "Don't give up! Try again, you can improve! 🔥"


def get_valid_marks():
    while True:
        try:
            marks = int(input("Enter marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("❌ Invalid marks! Please enter between 0 and 100.")
        except ValueError:
            print("❌ Invalid input! Please enter a number only.")


# Main Program
name = input("Enter student name: ")

marks = get_valid_marks()
grade, message = calculate_grade(marks)

print("\n📊 RESULT FOR", name.upper() + ":")
print(f"Marks: {marks}/100")
print(f"Grade: {grade}")
print(f"Message: {message}")
