students = {}  # Dictionary to store student name and score

while True:
    name = input("Enter student name (or type 'done' to finish): ")
    if name == 'done':
        break
    try:
        score = int(input(f"Enter score for {name}: "))
        students[name] = score
    except ValueError:
        print("Invalid input. Please enter a numeric score.")

#Print all students and their scores
print("\n--- Student Scores ---")
for name, score in students.items():
    print(f"{name}: {score}")

#Highest and Lowest scorer
highest = max(students, key=students.get)
lowest = min(students, key=students.get)
print(f"\nHighest scorer: {highest} ({students[highest]})")
print(f"Lowest scorer: {lowest} ({students[lowest]})")

#Average score
average = sum(students.values()) / len(students)
print(f"Average score: {average:.2f}")

#Assign grades
print("\n--- Grades ---")
for name, score in students.items():
    if score >= 70:
        grade = 'A'
    elif score >= 60:
        grade = 'B'
    elif score >= 50:
        grade = 'C'
    else:
        grade = 'F'
    print(f"{name}: {grade}")


#Bonus: Save results to a text file
with open("student_results.txt", "w") as file:
    file.write("--- Student Scores and Grades ---\n")
    for name, score in students.items():
        if score >= 70:
            grade = 'A'
        elif score >= 60:
            grade = 'B'
        elif score >= 50:
            grade = 'C'
        else:
            grade = 'F'
        file.write(f"{name}: Score = {score}, Grade = {grade}\n")
    file.write(f"\nHighest scorer: {highest} ({students[highest]})\n")
    file.write(f"Lowest scorer: {lowest} ({students[lowest]})\n")
    file.write(f"Average score: {average:.2f}\n")

print("\nResults saved to 'student_results.txt'")