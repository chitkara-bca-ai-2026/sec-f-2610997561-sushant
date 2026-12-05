import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(BASE_DIR, "students_data.csv")
THRESHOLD = 50

SAMPLE_ROWS = [
    ["Roll_No", "Name", "Subject", "Marks"],
    ["101", "Aman", "Python", "85"],
    ["102", "Riya", "Python", "92"],
    ["103", "Karan", "Python", "45"],
    ["104", "Neha", "Python", "78"],
    ["105", "Rohit", "Python", "38"],
    ["106", "Pooja", "Python", "82"],
]


def create_sample_file(filename):
    """Create students_data.csv with sample records if it does not exist yet."""
    if not os.path.exists(filename):
        with open(filename, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(SAMPLE_ROWS)
        print(f"Sample file '{filename}' created.")


def print_header():
    print(f"{'Roll_No':<10}{'Name':<15}{'Subject':<15}{'Marks':<6}")
    print("-" * 46)


def print_row(row):
    print(f"{row['Roll_No']:<10}{row['Name']:<15}{row['Subject']:<15}{row['Marks']:<6}")


def read_all_students(filename):
    try:
        with open(filename, mode="r", newline="") as file:
            reader = csv.DictReader(file)
            print("\n--- ALL STUDENTS ---")
            print_header()
            count = 0
            for row in reader:
                print_row(row)
                count += 1
            print("-" * 46)
            print(f"Total records: {count}")
    except FileNotFoundError:
        print(f"Error: '{filename}' not found.")


def filter_students_above_threshold(filename, threshold=50):
    try:
        with open(filename, mode="r", newline="") as file:
            reader = csv.DictReader(file)
            print(f"\n--- STUDENTS WITH MARKS > {threshold} ---")
            print_header()
            count = 0
            for row in reader:
                if int(row["Marks"]) > threshold:
                    print_row(row)
                    count += 1
            print("-" * 46)
            print(f"Total qualified students: {count}")
    except FileNotFoundError:
        print(f"Error: '{filename}' not found.")
    except ValueError:
        print("Error: Marks must be whole numbers in the CSV file.")


def main():
    create_sample_file(FILENAME)

    print("=" * 40)
    print("   STUDENT RESULT ANALYSIS SYSTEM")
    print("=" * 40)

    while True:
        print("\nSelect an operation:")
        print("1. Display All Students from CSV")
        print("2. Filter Students (Marks > 50)")
        print("3. Exit")

        choice = input("Enter choice (1-3): ").strip()

        if choice == "1":
            read_all_students(FILENAME)
        elif choice == "2":
            filter_students_above_threshold(FILENAME, THRESHOLD)
        elif choice == "3":
            print("Thank you for using Student Result Analysis System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()