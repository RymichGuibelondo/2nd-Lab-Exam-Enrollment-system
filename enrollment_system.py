students = {}


def add_student():
  student_id = input("Enter Student ID: ").strip()
  if student_id in students:
    print("Student ID already exists.")
    return

  name = input("Enter Full Name: ").strip()
  course = input("Enter Course: ").strip().upper()
  year_level = input("Enter Year Level: ").strip()

  students[student_id] = {
      "id": student_id,
      "name": name,
      "course": course,
      "year_level": year_level,
      "subjects": {},
  }
  print(f"Student {name} ({student_id}) added successfully!")


def view_students():
  if not students:
    print("No students found.")
    return

  print("\n--- LIST OF STUDENTS ---")
  for s in students.values():
    print(f"ID: {s['id']} | Name: {s['name']} | Course: {s['course']} | Year: {s['year_level']}")


def enroll_subject():
  student_id = input("Enter Student ID to enroll: ").strip()
  if student_id not in students:
    print("Student not found.")
    return

  subject_code = input("Enter Subject Code (e.g., IT 5/L): ").strip().upper()
  if subject_code in students[student_id]["subjects"]:
    print("Student is already enrolled in this subject.")
    return

  subject_name = input("Enter Subject Name: ").strip()
  try:
    units = int(input("Enter Units: ").strip())
    if units <= 0:
      print("Units must be a positive number.")
      return
  except ValueError:
    print("Invalid input. Units must be a number.")
    return

  students[student_id]["subjects"][subject_code] = {
      "name": subject_name,
      "units": units,
  }
  print(f"Enrolled {students[student_id]['name']} in {subject_code} ({units} units).")


def drop_subject():
  student_id = input("Enter Student ID: ").strip()
  if student_id not in students:
    print("Student not found.")
    return

  subjects = students[student_id]["subjects"]
  if not subjects:
    print("Student is not enrolled in any subjects.")
    return

  subject_code = input("Enter Subject Code to drop: ").strip().upper()
  if subject_code not in subjects:
    print("Subject not found in student's enrolled subjects.")
    return

  del subjects[subject_code]
  print(f"Dropped {subject_code} for {students[student_id]['name']}.")


def main():
  while True:
    print("\n=== ENROLLMENT SYSTEM ===")
    print("1. Add a student")
    print("2. View all students")
    print("3. Enroll a student in a subject")
    print("4. Drop a subject")
    print("0. Exit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
      add_student()
    elif choice == "2":
      view_students()
    elif choice == "3":
      enroll_subject()
    elif choice == "4":
      drop_subject()
    elif choice == "0":
      print("Goodbye!")
      break
    else:
      print("Invalid option. Please try again.")


if __name__ == "__main__":
  main()