
try:
    with open("notes.txt", "w", encoding="utf-8") as file:
        file.write("امروز برنامه‌نویسی پایتون تمرین کردم.\n")
        file.write("یک برنامه ساده نوشتم.\n")
        file.write("برای پروژه دانشگاه آماده شدم.\n")

    with open("notes.txt", "r", encoding="utf-8") as file:
        line_number = 1

        while True:
            line = file.readline()

            if not line:
                break

            print(f"{line_number}: {line.strip()}")
            line_number += 1

except OSError:
    print("خطایی هنگام کار با فایل رخ داد.")
