# Student Result Processing System
def input_marks():
    name = input("Enter Student Name: ")
    n = int(input("Enter number of subjects: "))
    marks = []
    for i in range(n):
        m = float(input(f"Enter marks for subject {i+1}: "))
        marks.append(m)
    return name, marks
def calculate_total_average(marks):
    total = sum(marks)
    average = total / len(marks)
    return total, average
def assign_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 50:
        return "C"
    else:
        return "Fail"
def display_result(name, total, average, grade):
    print("\n----- Student Result -----")
    print("Student Name :", name)
    print("Total Marks  :", total)
    print("Average     :", average)
    print("Grade       :", grade)
def main():
    name, marks = input_marks()
    total, average = calculate_total_average(marks)
    grade = assign_grade(average)
    display_result(name, total, average, grade)
main()