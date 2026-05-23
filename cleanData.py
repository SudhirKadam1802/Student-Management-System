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


print("🔄 Cleaning up existing data...")

# --------------------
# DELETE ALL EXISTING DATA
# --------------------

print("\n📋 Removing old data:")

# Delete all users except superusers
users_deleted = User.objects.filter(is_superuser=False).delete()
print(f"   ✓ Deleted {users_deleted[0]} users")

# Delete all teachers
teachers_deleted = Teacher.objects.all().delete()
print(f"   ✓ Deleted {teachers_deleted[0]} teachers")

# Delete all students
students_deleted = Student.objects.all().delete()
print(f"   ✓ Deleted {students_deleted[0]} students")

# Delete all classrooms
classrooms_deleted = ClassRoom.objects.all().delete()
print(f"   ✓ Deleted {classrooms_deleted[0]} classrooms")

# Delete all subjects
subjects_deleted = Subject.objects.all().delete()
print(f"   ✓ Deleted {subjects_deleted[0]} subjects")

print("\n✅ All existing data removed!\n")

# --------------------
# CREATE GROUPS
# --------------------

print("👥 Creating groups:")

admin_group, _ = Group.objects.get_or_create(name="Admin")
print("   ✓ Admin group")

teacher_group, _ = Group.objects.get_or_create(name="Teacher")
print("   ✓ Teacher group")

student_group, _ = Group.objects.get_or_create(name="Student")
print("   ✓ Student group")

# --------------------
# CREATE ADMIN USER
# --------------------

print("\n👨‍💼 Creating admin user:")

admin = User.objects.create_user(
    username="admin",
    email="admin@school.com",
    password="admin123"
)
admin.is_staff = True
admin.is_superuser = True
admin.save()
admin.groups.add(admin_group)
print(f"   ✓ admin (admin123) - Full system access")

# --------------------
# CREATE TEACHERS
# --------------------

print("\n👨‍🏫 Creating teacher users and profiles:")

teacher_data = [
    {
        "username": "mrsmith",
        "password": "teacher123",
        "email": "smith@school.com",
        "name_first": "John",
        "name_last": "Smith",
        "phone": "9876543210",
        "qualification": "M.Sc Physics, B.Ed"
    },
    {
        "username": "msjones",
        "password": "teacher123",
        "email": "jones@school.com",
        "name_first": "Sarah",
        "name_last": "Jones",
        "phone": "9876543211",
        "qualification": "M.Sc Chemistry, B.Ed"
    },
    {
        "username": "mrwilson",
        "password": "teacher123",
        "email": "wilson@school.com",
        "name_first": "David",
        "name_last": "Wilson",
        "phone": "9876543212",
        "qualification": "M.A English, B.Ed"
    }
]

teachers_list = []
for data in teacher_data:
    teacher_user = User.objects.create_user(
        username=data["username"],
        email=data["email"],
        password=data["password"],
        first_name=data["name_first"],
        last_name=data["name_last"]
    )
    teacher_user.groups.add(teacher_group)
    
    teacher = Teacher.objects.create(
        user=teacher_user,
        phone=data["phone"],
        qualification=data["qualification"]
    )
    teachers_list.append(teacher)
    print(f"   ✓ {data['username']} ({data['password']}) - {data['name_first']} {data['name_last']}")

# --------------------
# CREATE CLASSES
# --------------------

print("\n🏛️ Creating classrooms:")

class_data = [
    {"name": "Class 10", "section": "A"},
    {"name": "Class 10", "section": "B"},
    {"name": "Class 11", "section": "A"}
]

classes_list = []
for data in class_data:
    classroom = ClassRoom.objects.create(
        name=data["name"],
        section=data["section"]
    )
    classes_list.append(classroom)
    print(f"   ✓ {data['name']} - Section {data['section']}")

# --------------------
# CREATE SUBJECTS
# --------------------

print("\n📚 Creating subjects:")

subject_data = [
    # Class 10-A subjects
    {"name": "Physics", "classroom": classes_list[0], "teacher": teachers_list[0]},
    {"name": "Chemistry", "classroom": classes_list[0], "teacher": teachers_list[1]},
    {"name": "English", "classroom": classes_list[0], "teacher": teachers_list[2]},
    
    # Class 10-B subjects
    {"name": "Physics", "classroom": classes_list[1], "teacher": teachers_list[0]},
    {"name": "Chemistry", "classroom": classes_list[1], "teacher": teachers_list[1]},
    {"name": "Mathematics", "classroom": classes_list[1], "teacher": teachers_list[2]},
    
    # Class 11-A subjects
    {"name": "Physics", "classroom": classes_list[2], "teacher": teachers_list[0]},
    {"name": "Chemistry", "classroom": classes_list[2], "teacher": teachers_list[1]},
]

for data in subject_data:
    subject = Subject.objects.create(
        name=data["name"],
        classroom=data["classroom"],
        teacher=data["teacher"]
    )
    print(f"   ✓ {data['name']} - {data['classroom'].name} {data['classroom'].section} - Taught by {data['teacher'].user.first_name}")

# --------------------
# CREATE STUDENTS
# --------------------

print("\n👨‍🎓 Creating student users and profiles:")

student_data = [
    # Class 10-A Students
    {
        "username": "rahul",
        "password": "student123",
        "email": "rahul@school.com",
        "name_first": "Rahul",
        "name_last": "Kumar",
        "roll_no": 1,
        "classroom": 0
    },
    {
        "username": "priya",
        "password": "student123",
        "email": "priya@school.com",
        "name_first": "Priya",
        "name_last": "Singh",
        "roll_no": 2,
        "classroom": 0
    },
    {
        "username": "amit",
        "password": "student123",
        "email": "amit@school.com",
        "name_first": "Amit",
        "name_last": "Patel",
        "roll_no": 3,
        "classroom": 0
    },
    
    # Class 10-B Students
    {
        "username": "neha",
        "password": "student123",
        "email": "neha@school.com",
        "name_first": "Neha",
        "name_last": "Sharma",
        "roll_no": 1,
        "classroom": 1
    },
    {
        "username": "vikram",
        "password": "student123",
        "email": "vikram@school.com",
        "name_first": "Vikram",
        "name_last": "Reddy",
        "roll_no": 2,
        "classroom": 1
    },
    {
        "username": "isha",
        "password": "student123",
        "email": "isha@school.com",
        "name_first": "Isha",
        "name_last": "Gupta",
        "roll_no": 3,
        "classroom": 1
    },
    
    # Class 11-A Students
    {
        "username": "arjun",
        "password": "student123",
        "email": "arjun@school.com",
        "name_first": "Arjun",
        "name_last": "Nair",
        "roll_no": 1,
        "classroom": 2
    },
    {
        "username": "ananya",
        "password": "student123",
        "email": "ananya@school.com",
        "name_first": "Ananya",
        "name_last": "Das",
        "roll_no": 2,
        "classroom": 2
    },
]

for data in student_data:
    student_user = User.objects.create_user(
        username=data["username"],
        email=data["email"],
        password=data["password"],
        first_name=data["name_first"],
        last_name=data["name_last"]
    )
    student_user.groups.add(student_group)
    
    student = Student.objects.create(
        user=student_user,
        roll_no=data["roll_no"],
        classroom=classes_list[data["classroom"]]
    )
    print(f"   ✓ {data['username']} (student123) - {data['name_first']} {data['name_last']} - Roll {data['roll_no']} - {classes_list[data['classroom']].name} {classes_list[data['classroom']].section}")

print("\n" + "="*80)
print("✅ DATA RESET COMPLETE!")
print("="*80)

print("\n📊 Summary:")
print(f"   • 1 Admin user")
print(f"   • 3 Teachers")
print(f"   • 3 Classes")
print(f"   • 8 Subjects")
print(f"   • 8 Students")

print("\n👤 Login Credentials:")
print("\n   ADMIN:")
print("      Username: admin")
print("      Password: admin123")
print("\n   TEACHERS (All use password: teacher123):")
print("      mrsmith      (John Smith - Physics)")
print("      msjones      (Sarah Jones - Chemistry)")
print("      mrwilson     (David Wilson - English)")
print("\n   STUDENTS (All use password: student123):")
print("      rahul, priya, amit       (Class 10-A)")
print("      neha, vikram, isha       (Class 10-B)")
print("      arjun, ananya            (Class 11-A)")

print("\n" + "="*80)
print("✨ Ready to use! Start with admin / admin123")
print("="*80)
