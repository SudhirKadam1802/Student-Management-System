import os
import django

# setup django
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "core.settings"
)

django.setup()

from django.contrib.auth.models import User, Group

from teachers.models import Teacher
from students.models import Student
from classroom.models import ClassRoom
from subjects.models import Subject


print("Adding Dummy Data...")

# --------------------
# CREATE GROUPS
# --------------------

admin_group, _ = Group.objects.get_or_create(name="Admin")
teacher_group, _ = Group.objects.get_or_create(name="Teacher")
student_group, _ = Group.objects.get_or_create(name="Student")

print("Groups created/verified")

# --------------------
# USERS
# --------------------

admin = User.objects.create_user(
    username="admin1",
    password="admin123"
)

teacher_user1 = User.objects.create_user(
    username="teacher1",
    password="123"
)

teacher_user2 = User.objects.create_user(
    username="teacher2",
    password="123"
)

student_user1 = User.objects.create_user(
    username="student1",
    password="123"
)

student_user2 = User.objects.create_user(
    username="student2",
    password="123"
)

student_user3 = User.objects.create_user(
    username="student3",
    password="123"
)

admin.is_staff = True
admin.is_superuser = True
admin.save()
admin.groups.add(admin_group)

# Assign groups to teachers
teacher_user1.groups.add(teacher_group)
teacher_user2.groups.add(teacher_group)

# Assign groups to students
student_user1.groups.add(student_group)
student_user2.groups.add(student_group)
student_user3.groups.add(student_group)

print("Users created and assigned to groups")

# --------------------
# TEACHERS
# --------------------

teacher1 = Teacher.objects.create(
    user=teacher_user1,
    phone="9999991111",
    qualification="MCA"
)

teacher2 = Teacher.objects.create(
    user=teacher_user2,
    phone="9999992222",
    qualification="BTech"
)


# --------------------
# CLASS
# --------------------

class1 = ClassRoom.objects.create(
    name="Class 10",
    section="A"
)

class2 = ClassRoom.objects.create(
    name="Class 10",
    section="B"
)


# --------------------
# STUDENTS
# --------------------

Student.objects.create(
    user=student_user1,
    roll_no=1,
    classroom=class1
)

Student.objects.create(
    user=student_user2,
    roll_no=2,
    classroom=class1
)

Student.objects.create(
    user=student_user3,
    roll_no=3,
    classroom=class2
)


# --------------------
# SUBJECTS
# --------------------

Subject.objects.create(
    name="Math",
    classroom=class1,
    teacher=teacher1
)

Subject.objects.create(
    name="Science",
    classroom=class1,
    teacher=teacher2
)

Subject.objects.create(
    name="English",
    classroom=class2,
    teacher=teacher1
)


print("Dummy Data Added Successfully")