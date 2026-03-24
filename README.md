
# InternshipMatcher

A CLI-based Python application that matches students with internship opportunities using skill-based filtering and JSON data storage. This project simulates a backend system similar to what real companies use to match candidates to internships based on skills and interests.

---

## Features
- Add and manage student profiles
- Add and manage internship listings
- Match students to internships based on skills
- Match internships to students based on skills
- Persistent storage using JSON
- Clean and professional CLI interface

---

## Tech Used
- Python 3.10+  
- JSON for persistent storage  
- Command-line interface (CLI)  

---

## Installation

1. **Clone the repository**:

```bash
git clone https://github.com/YOUR-USERNAME/internship-matcher.git
````

2. **Navigate to the folder**:

```bash
cd internship-matcher
```

3. **Run the program**:

```bash
python main.py
```

---

## Usage

Once you run the program, you will see a menu:

```
=== Internship Matcher ===
1. Add Student
2. View Students
3. Add Internship
4. View Internships
5. Match Students to Internships
6. Match Internships to Students
7. Exit
Select an option:
```

* **Add Student:** Enter name, skills, and interests
* **Add Internship:** Enter title, company, required skills, and duration
* **View:** See all students or internships
* **Match:** See students matched to internships and vice versa

### Example Output

**Students:**

```
ID: 1, Name: Nadia Yousaf, Skills: python, sql, Interests: backend
ID: 2, Name: Ali Khan, Skills: html, css, Interests: frontend
```

**Internships:**

```
ID: 1, Title: Backend Developer Intern, Company: Te#ch Solutions, Skills: python, sql, Duration: 3 months
ID: 2, Title: Frontend Developer Intern, Company: Webify, Skills: html, css, Duration: 2 months
```

**Matching:**

```
Nadia Yousaf matches:
 - Backend Developer Intern at Tech Solutions (Skills matched: python, sql)

Ali Khan matches:
 - Frontend Developer Intern at Webify (Skills matched: html, css)
```
## Screen Shots
#Main Menu 
<img width="1920" height="921" alt="Screenshot (1388)" src="https://github.com/user-attachments/assets/e9dd18ca-fd8a-4e72-beb2-1f20e1a9b768" />
##Add and View Student:
<img width="1920" height="586" alt="Screenshot (1389)" src="https://github.com/user-attachments/assets/ae7e5222-d8b7-4347-924b-110ed1f80ebd" />
##Add INternship:
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/e7990196-30c7-460a-85f6-5aa22a07a6f4" />
##Git initialize:
<img width="1920" height="706" alt="Screenshot (1393)" src="https://github.com/user-attachments/assets/13cbeecf-99ac-4710-8d2a-7ef2c1bde657" />

## Future Improvements

* Add delete/edit functionality for students and internships
* Add match scoring percentage
* Add search/filter for students and internships
* Build a GUI or web version
## Author

Nadia Yousaf

