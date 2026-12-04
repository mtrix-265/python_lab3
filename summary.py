import os

FOLDER = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(FOLDER, "students.txt")
RESULT_FILE = os.path.join(FOLDER, "summary.txt")

students = []

with open(DATA_FILE, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line == "":
            continue
        fields = line.split("|")
        if len(fields) == 3:
            student = {
                "id": fields[0],
                "name": fields[1],
                "score": float(fields[2])
            }
            students.append(student)

if len(students) == 0:
    result = "Khong co du lieu"
else:
    total = 0
    passed = 0
    count = 0

    for student in students:
        total += student["score"]
        count += 1
        if student["score"] >= 5:
            passed += 1

    average = total / count
    result = "So sinh vien: {}\n".format(count)
    result += "Diem trung binh: {:.2f}\n".format(average)
    result += "So sinh vien dat (diem >= 5): {}".format(passed)

print(result)

with open(RESULT_FILE, "w", encoding="utf-8") as f:
    f.write(result)
