students=[]


def add_student(name):
    students.append(name)


def view_students():
    print(students)


def update_student(old,new):
    index = students.index(old)
    students[index]=new


def delete_student(name):
    students.remove(name)



add_student("Nafih")
add_student("Rahul")

view_students()

update_student(
"Nafih",
"Muhammed Nafih"
)

view_students()

delete_student("Rahul")

view_students()