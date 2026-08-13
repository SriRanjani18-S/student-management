class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def __str__(self):
        # TODO: return a readable string like "Alice - Grade: 90"
        pass


students = []  # this list will hold Student objects


def add_student():
    name = input("Enter student name: ")
    grade = input("Enter student grade: ")
    # TODO: create a Student object and append it to `students`
    pass


def view_students():
    if not students:
        print("No students yet.")
        return
    # TODO: loop through `students` and print each one
    pass


def search_student():
    name = input("Enter name to search: ")
    # TODO: loop through `students`, find one whose .name matches,
    # print it if found, otherwise print "Not found"
    pass


def delete_student():
    name = input("Enter name to delete: ")
    # TODO: find the student with this name and remove them from the list
    # hint: students.remove(student_object)
    pass


while True:
    print("\n1. Add student\n2. View all\n3. Search\n4. Delete\n5. Quit")
    choice = input("Choose an option: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        break
    else:
        print("Invalid choice, try again.")