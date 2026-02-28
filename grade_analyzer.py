# Name: Kunal Jong
# Roll Number: [ ]
# Assignment: Python Functions & Modularity

def process_scores(students):
    """
    Takes dictionary of {name: [scores]}
    Returns dictionary of {name: average_score}
    """
    averages = {}

    for name, scores in students.items():
        total = 0
        count = 0

        for score in scores:
            total += score
            count += 1

        avg = round(total / count, 2)
        averages[name] = avg

    return averages


def classify_grades(averages):
    """
    Takes dictionary of {name: average}
    Returns dictionary of {name: (average, grade)}
    """
    # Grading thresholds (defined locally, not global)
    A_grade = 90
    B_grade = 75
    C_grade = 60

    classified = {}

    for name, avg in averages.items():
        if avg >= A_grade:
            grade = "A"
        elif avg >= B_grade:
            grade = "B"
        elif avg >= C_grade:
            grade = "C"
        else:
            grade = "F"

        classified[name] = (avg, grade)

    return classified


def generate_report(classified, passing_avg=70):
    """
    Prints formatted report
    Returns number of students who passed
    """
    print("===== Student Grade Report =====")

    total_students = 0
    passed = 0

    for name, (avg, grade) in classified.items():
        total_students += 1

        if avg >= passing_avg:
            status = "PASS"
            passed += 1
        else:
            status = "FAIL"

        print(f"{name:<10} | Avg: {avg:.2f} | Grade: {grade} | Status: {status}")

    failed = total_students - passed

    print("================================")
    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")

    return passed


# ===== Main Block =====
if __name__ == "__main__":
    students = {
        "Alice": [85, 88, 90, 82],
        "Bob": [60, 65, 58, 67],
        "Clara": [95, 98, 94, 98]
    }

    averages = process_scores(students)
    classified = classify_grades(averages)
    generate_report(classified)