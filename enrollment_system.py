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


def main():
  while True:
    print("\n=== ENROLLMENT SYSTEM ===")
    print("1. Add a student")
    print("2. View all students")
    print("0. Exit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
      add_student()
    elif choice == "2":
      view_students()
    elif choice == "0":
      print("Goodbye!")
      break
    else:
      print("Invalid option. Please try again.")


if __name__ == "__main__":
  main()