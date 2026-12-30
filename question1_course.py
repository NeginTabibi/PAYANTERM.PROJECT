
class Course:
    def __init__(self, title, instructor, capacity):
        self.title = title
        self.instructor = instructor
        self.capacity = capacity
        self.students = []

    def enroll(self, student_name):
        if student_name in self.students:
            print("این دانشجو قبلاً ثبت‌نام کرده است.")
        elif len(self.students) < self.capacity:
            self.students.append(student_name)
            print(f"{student_name} با موفقیت ثبت‌نام شد.")
        else:
            print("ظرفیت دوره تکمیل است.")

    def get_status(self):
        registered = len(self.students)
        remaining = self.capacity - registered
        percentage = (registered / self.capacity) * 100 if self.capacity > 0 else 0

        return {
            "registered_students": registered,
            "remaining_capacity": remaining,
            "completion_percentage": percentage
        }

    def __str__(self):
        return (
            f"عنوان دوره: {self.title}\n"
            f"نام مدرس: {self.instructor}\n"
            f"تعداد دانشجویان ثبت‌نام‌شده: {len(self.students)}"
        )

    def __gt__(self, other):
        return len(self.students) > len(other.students)


course1 = Course("Python", "Ali Ahmadi", 3)
course2 = Course("Database", "Sara Mohammadi", 4)

course1.enroll("Reza")
course1.enroll("Mina")
course1.enroll("Nima")
course1.enroll("Reza")
course1.enroll("Ali")

course2.enroll("Sara")
course2.enroll("Amir")

print("\nاطلاعات دوره اول:")
print(course1)
print("وضعیت دوره اول:", course1.get_status())

print("\nاطلاعات دوره دوم:")
print(course2)
print("وضعیت دوره دوم:", course2.get_status())

if course1 > course2:
    print("\nتعداد دانشجویان دوره اول بیشتر است.")
elif course2 > course1:
    print("\nتعداد دانشجویان دوره دوم بیشتر است.")
else:
    print("\nتعداد دانشجویان دو دوره برابر است.")
