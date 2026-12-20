import csv
import json
import requests

# Function to calculate total marks
def calculate_total(marks):
    return sum(marks)

# Function to calculate grade
def calculate_grade(total):
    percentage = total / 3

    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

# Function to read CSV file
def read_students(filename):
    students = []

    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            students.append(row)

    return students

# Function to fetch supplementary data from REST API
def fetch_api_data():
    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    return response.json()

# Main function
def main():

    # Read student records
    students = read_students("students.csv")

    # Fetch API data
    api_data = fetch_api_data()

    # Create dictionary for API information
    api_dict = {}

    for user in api_data:
        api_dict[user["id"]] = {
            "email": user["email"],
            "city": user["address"]["city"],
            "company": user["company"]["name"]
        }

    # List to store final results
    results = []

    # Process each student
    for student in students:

        student_id = int(student["student_id"])

        marks = [
            int(student["python_marks"]),
            int(student["maths_marks"]),
            int(student["science_marks"])
        ]

        total = calculate_total(marks)
        percentage = total / 3
        grade = calculate_grade(total)

        supplementary = api_dict.get(student_id, {})

        student_result = {
            "student_id": student_id,
            "name": student["name"],
            "marks": {
                "python": marks[0],
                "maths": marks[1],
                "science": marks[2]
            },
            "total": total,
            "percentage": round(percentage, 2),
            "grade": grade,
            "supplementary_data": supplementary
        }

        results.append(student_result)

    # Save combined results to JSON file
    with open("student_results.json", "w") as file:
        json.dump(results, file, indent=4)

    print("STUDENT RECORDS")
    print("------------------------------")

    for student in results:
        print("Name:", student["name"])
        print("Total:", student["total"])
        print("Percentage:", student["percentage"])
        print("Grade:", student["grade"])
        print("------------------------------")

    print("\nAPI data fetched successfully!")
    print("JSON file created successfully!")
    print("WEEK 1 EXPERIMENT COMPLETED SUCCESSFULLY")


# Execute main function
if __name__ == "__main__":
    main()