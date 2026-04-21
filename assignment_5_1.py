import json

# -----------------------------
# Student Grade Tracking System
# -----------------------------

# Initial Data
students = {
    "S001": {
        "name": "Alice",
        "grades": [85, 90, 78, 92],
        "attendance": 0.90,
        "projects": {"proj1": 95, "proj2": 88}
    },
    "S002": {
        "name": "Bob",
        "grades": [75, 80, 70, 85],
        "attendance": 0.88,
        "projects": {"proj1": 82, "proj2": 79}
    },
    "S003": {
        "name": "Charlie",
        "grades": [92, 95, 89, 94],
        "attendance": 0.96,
        "projects": {"proj1": 97, "proj2": 93}
    },
    "S004": {
        "name": "David",
        "grades": [55, 60, 58, 62],
        "attendance": 0.70,
        "projects": {"proj1": 60, "proj2": 55}
    },
    "S005": {
        "name": "Eva",
        "grades": [88, 91, 85, 90],
        "attendance": 0.93,
        "projects": {"proj1": 90, "proj2": 92}
    }
}

# -----------------------------
# Functions
# -----------------------------

def add_student(students, student_id, name):
    students[student_id] = {
        "name": name,
        "grades": [],
        "attendance": 0.0,
        "projects": {}
    }


def add_grade(students, student_id, grade):
    if student_id in students:
        students[student_id]["grades"].append(grade)


def calculate_test_average(students, student_id):
    grades = students[student_id]["grades"]
    return sum(grades) / len(grades) if grades else 0


def calculate_project_average(students, student_id):
    projects = students[student_id]["projects"].values()
    return sum(projects) / len(projects) if projects else 0


def calculate_final_score(students, student_id):
    test_avg = calculate_test_average(students, student_id)
    project_avg = calculate_project_average(students, student_id)
    attendance_score = students[student_id]["attendance"] * 100

    final_score = (
        test_avg * 0.60 +
        project_avg * 0.25 +
        attendance_score * 0.15
    )
    return final_score


def get_letter_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def save_to_file(students, filename):
    with open(filename, "w") as file:
        json.dump(students, file, indent=4)




# -----------------------------
# Generate Report
# -----------------------------

def generate_report(students):
    report = "=== STUDENT GRADE REPORT ===\n\n"
    scores = []

    for sid, data in students.items():
        test_avg = calculate_test_average(students, sid)
        project_avg = calculate_project_average(students, sid)
        final_score = calculate_final_score(students, sid)
        letter = get_letter_grade(final_score)

        scores.append((data["name"], final_score))

        report += f"Student: {data['name']} (ID: {sid})\n"
        report += f"  Test Average: {test_avg:.2f}\n"
        report += f"  Project Average: {project_avg:.2f}\n"
        report += f"  Attendance: {data['attendance']*100:.1f}%\n"
        report += f"  Final Score: {final_score:.2f}\n"
        report += f"  Letter Grade: {letter}\n\n"

    # Class Statistics
    class_avg = sum(score for _, score in scores) / len(scores)

    top_3 = sorted(scores, key=lambda x: x[1], reverse=True)[:3]
    at_risk = [(name, score) for name, score in scores if score < 60]

    report += "Class Statistics:\n"
    report += f"  Class Average: {class_avg:.2f}\n"

    report += "  Top 3: "
    report += ", ".join([f"{name} ({score:.2f})" for name, score in top_3])
    report += "\n"

    if at_risk:
        report += "  At Risk: "
        report += ", ".join([f"{name} ({score:.2f})" for name, score in at_risk])
    else:
        report += "  At Risk: None"

    return report


# -----------------------------
# Main Execution
# -----------------------------

report = generate_report(students)

# Print report
print(report)

# Save report
with open("student_report.txt", "w") as file:
    file.write(report)

print("\nReport saved to: student_report.txt")

# Save raw student data
save_to_file(students, "students_data.json")