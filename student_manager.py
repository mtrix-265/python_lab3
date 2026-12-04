import os

# Duong dan cac tep nam cung thu muc voi file Python
FOLDER = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(FOLDER, "students.txt")


def load_students(filename):
    students = []
    if not os.path.exists(filename):
        return students

    with open(filename, "r", encoding="utf-8") as f:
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
    return students


def save_students(students, filename):
    with open(filename, "w", encoding="utf-8") as f:
        for student in students:
            f.write(student["id"] + "|" + student["name"] + "|" +
                    str(student["score"]) + "\n")
    print("Da luu du lieu.")


def show_students(students):
    if len(students) == 0:
        print("Khong co du lieu.")
        return

    print("\nDANH SACH SINH VIEN")
    print("{:<10} {:<25} {:>6}".format("Ma SV", "Ho ten", "Diem"))
    for student in students:
        print("{:<10} {:<25} {:>6.2f}".format(
            student["id"], student["name"], student["score"]))


def search_student(students, student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def add_student(students):
    student_id = input("Nhap ma sinh vien: ").strip()
    name = input("Nhap ho ten: ").strip()

    if student_id == "" or name == "":
        print("Ma sinh vien va ho ten khong duoc rong.")
        return
    if "|" in student_id or "|" in name or "\n" in student_id or "\n" in name:
        print("Ma va ten khong duoc chua ky tu | hoac xuong dong.")
        return
    if search_student(students, student_id) is not None:
        print("Ma sinh vien da ton tai.")
        return

    try:
        score = float(input("Nhap diem (0-10): "))
    except ValueError:
        print("Diem phai la mot so.")
        return

    if score < 0 or score > 10:
        print("Diem phai nam trong khoang 0 den 10.")
        return

    student = {"id": student_id, "name": name, "score": score}
    students.append(student)
    print("Them sinh vien thanh cong.")


def calculate_average(students):
    if len(students) == 0:
        return None
    total = 0
    for student in students:
        total += student["score"]
    return total / len(students)


def classify(score):
    if score >= 8:
        return "Gioi"
    elif score >= 6.5:
        return "Kha"
    elif score >= 5:
        return "Trung binh"
    else:
        return "Yeu"


def show_statistics(students):
    average = calculate_average(students)
    if average is None:
        print("Khong co du lieu.")
        return
    print("So sinh vien:", len(students))
    print("Diem trung binh: {:.2f}".format(average))


def show_classification(students):
    if len(students) == 0:
        print("Khong co du lieu.")
        return
    print("\nDANH SACH XEP LOAI")
    for student in students:
        print("{} | {} | {:.2f} | {}".format(
            student["id"], student["name"], student["score"],
            classify(student["score"])))


def main():
    students = load_students(DATA_FILE)

    while True:
        print("\n===== QUAN LY DIEM SINH VIEN =====")
        print("1. Hien thi danh sach")
        print("2. Them sinh vien")
        print("3. Tim kiem theo ma")
        print("4. Thong ke")
        print("5. Xep loai")
        print("6. Luu du lieu")
        print("0. Luu va thoat")

        choice = input("Nhap lua chon: ").strip()

        if choice == "1":
            show_students(students)
        elif choice == "2":
            add_student(students)
        elif choice == "3":
            student_id = input("Nhap ma sinh vien can tim: ").strip()
            student = search_student(students, student_id)
            if student is None:
                print("Khong tim thay sinh vien.")
            else:
                print("{} | {} | {:.2f}".format(
                    student["id"], student["name"], student["score"]))
        elif choice == "4":
            show_statistics(students)
        elif choice == "5":
            show_classification(students)
        elif choice == "6":
            save_students(students, DATA_FILE)
        elif choice == "0":
            save_students(students, DATA_FILE)
            print("Ket thuc chuong trinh.")
            break
        else:
            print("Lua chon khong hop le. Vui long nhap lai.")


if __name__ == "__main__":
    main()
