import json
import os

STUDENTS_FILE = "students.json"
INTERNSHIPS_FILE = "internships.json"

# ---------- Helpers ----------
def load_data(file):
    if os.path.exists(file):
        try:
            with open(file, "r") as f:
                content = f.read().strip()
                if content == "":
                    return []
                return json.loads(content)
        except json.JSONDecodeError:
            return []
    return []

def save_data(file, data):
    with open(file, "w") as f:
        json.dump(data, f, indent=2)

def generate_id(data):
    return max([item["id"] for item in data], default=0) + 1


# ---------- Student Functions ----------
def add_student():
    students = load_data(STUDENTS_FILE)

    name = input("Student Name: ").strip()
    skills = input("Skills (comma separated): ").split(",")
    interests = input("Interests (comma separated): ").split(",")

    students.append({
        "id": generate_id(students),
        "name": name,
        "skills": [s.strip().lower() for s in skills if s.strip() != ""],
        "interests": [i.strip().lower() for i in interests if i.strip() != ""]
    })

    save_data(STUDENTS_FILE, students)
    print(f"Student '{name}' added!\n")


def view_students():
    students = load_data(STUDENTS_FILE)
    if not students:
        print("No students found.\n")
        return

    for s in students:
        print(f"ID: {s['id']}, Name: {s['name']}, Skills: {', '.join(s['skills'])}, Interests: {', '.join(s['interests'])}")
    print()


# ---------- Internship Functions ----------
def add_internship():
    internships = load_data(INTERNSHIPS_FILE)

    title = input("Internship Title: ").strip()
    company = input("Company: ").strip()
    skills = input("Required Skills (comma separated): ").split(",")
    duration = input("Duration (e.g., 3 months): ").strip()

    internships.append({
        "id": generate_id(internships),
        "title": title,
        "company": company,
        "required_skills": [s.strip().lower() for s in skills if s.strip() != ""],
        "duration": duration
    })

    save_data(INTERNSHIPS_FILE, internships)
    print(f"Internship '{title}' added!\n")


def view_internships():
    internships = load_data(INTERNSHIPS_FILE)
    if not internships:
        print("No internships found.\n")
        return

    for i in internships:
        print(f"ID: {i['id']}, Title: {i['title']}, Company: {i['company']}, Skills: {', '.join(i['required_skills'])}, Duration: {i['duration']}")
    print()


# ---------- Matching Logic ----------
def match_students_to_internships():
    students = load_data(STUDENTS_FILE)
    internships = load_data(INTERNSHIPS_FILE)

    if not students or not internships:
        print("Add students and internships first!\n")
        return

    for student in students:
        matched = []

        for internship in internships:
            common_skills = set(student['skills']) & set(internship['required_skills'])

            if common_skills:
                matched.append(
                    f"{internship['title']} at {internship['company']} "
                    f"(Skills matched: {', '.join(common_skills)})"
                )

        if matched:
            print(f"\n{student['name']} matches:")
            for m in matched:
                print(" - " + m)
        else:
            print(f"\n{student['name']} has no matches.")

    print()


def match_internships_to_students():
    students = load_data(STUDENTS_FILE)
    internships = load_data(INTERNSHIPS_FILE)

    if not students or not internships:
        print("Add students and internships first!\n")
        return

    for internship in internships:
        matched = []

        for student in students:
            common_skills = set(student['skills']) & set(internship['required_skills'])

            if common_skills:
                matched.append(
                    f"{student['name']} (Skills matched: {', '.join(common_skills)})"
                )

        if matched:
            print(f"\nInternship '{internship['title']}' matches:")
            for m in matched:
                print(" - " + m)
        else:
            print(f"\nInternship '{internship['title']}' has no matches.")

    print()


# ---------- CLI ----------
def main_menu():
    while True:
        print("=== Internship Matcher ===")
        print("1. Add Student")
        print("2. View Students")
        print("3. Add Internship")
        print("4. View Internships")
        print("5. Match Students to Internships")
        print("6. Match Internships to Students")
        print("7. Exit")

        choice = input("Select an option: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            add_internship()
        elif choice == "4":
            view_internships()
        elif choice == "5":
            match_students_to_internships()
        elif choice == "6":
            match_internships_to_students()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.\n")


if __name__ == "__main__":
    main_menu()