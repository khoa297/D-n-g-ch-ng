# ============================ TÀI KHOẢN =============================
accounts = {}
def register():
    username = input("Nhập username: ")
    if username in accounts:
        print("Tài khoản đã tồn tại!")
        return
    password = input("Nhập password: ")
    accounts[username] = password
    print("Đăng ký thành công!")

def login():
    username = input("Username: ")
    password = input("Password: ")
    if accounts.get(username) == password:
        print("Đăng nhập thành công!")
        return True
    else:
        print("Sai tài khoản hoặc mật khẩu!")
        return False

# =================== DỮ LIỆU =====================
students = []
subjects = []
classes = []
faculties = []

# =================== SINH VIÊN ===================
def show_students():
    student_id = input("Nhập mã SV cần sửa: ")
    for sv in students:
        if sv["id"] == student_id:
            sv["name"] = input("Tên mới: ")
            sv["lop"] = input("Lớp mới: ")
            sv["Khoa"] = input("Khoa mới: ")
            print("Đã cập nhật!")
            return
    print("Không tìm thấy!")

# ================== MÔN HỌC ====================
def add_subject():
    name = input("Tên môn: ")
    subjects.append(name)

def delete_subjects():
    name = input("Tên môn cần xóa: ")
    if name in subjects:
        subjects.remove(name)
def assign_subject_to_student():
    for sv in students:
        if sv["id"] == id:
            sv["Marks"] ["subject"] = 0
            print("Đã gán môn!")
            return

# =================== ĐIỂM =====================
def enter_mark():
    student_id = input("Mã SV: ")
    subject = input("Môn: ")
    mark = float(input("Điểm: "))

    for sv in students:
        if sv["id"] == student_id:
            sv["Marks"][subject] = mark
            classify(sv)
            return

def classify(sv):
    if not sv["Marks"]:
        return
    avg = sum(sv["Marks"].values()) / len(sv["Marks"])
    if avg >= 8:
        sv["hocluc"] = "Giỏi"
    elif avg >= 6.5:
        sv["hocluc"] = "Khá"
    elif avg >= 5:
        sv["hocluc"] = "Trung bình"
    else :
        sv["hocluc"] = "Yếu"

#===================== LỚP / KHOA ========================
def add_class():
    name = input("Tên lớp: ")
    classes.append(name)
def add_faculty():
    name = input("Tên khoa: ")
    faculties.append(name)
def show_by_class():
    lop = input("Nhập lớp: ")
    for sv in students:
        if sv["lop"] == lop:
            print(sv)
def show_by_faculty():
    khoa = input("Nhập khoa: ")
    for sv in students:
        if sv["khoa"] == khoa:
            print(sv)

#===================== THỐNG KÊ ===========================
def menu():
    while True:
        print("\n==== MENU ====")
        print("1. Thêm SV")
        print("2. Sửa SV")
        print("3. Xóa SV")
        print("4. DS SV")
        print("5. Nhập điểm")
        print("6. Thêm môn")
        print("7. Gán môn cho SV")
        print("8. DS môn")
        print("9. Thêm lớp")
        print("10. Thêm khoa")
        print("11. Xem theo lớp")
        print("12. Xem theo khoa")
        print("13. Thống kê")
        print("0. Thoát")

        choice = input("Chọn: ")

        if choice == "1": print("Chưa làm chức năng thêm SV")
        elif choice == "2": print("Chưa làm chức năng sửa SV")
        elif choice == "3": print("Chưa làm chức năng xóa SV")
        elif choice == "4": show_students()
        elif choice == "5": enter_mark()
        elif choice == "6": add_subject()
        elif choice == "7": assign_subject_to_student()
        elif choice == "8": print("Chưa làm show_subjects")
        elif choice == "9": add_class()
        elif choice == "10": add_faculty()
        elif choice == "11": show_by_class()
        elif choice == "12": show_by_faculty()
        elif choice == "13": print("Chưa làm statistics")
        elif choice == "0": break
        else: print("Sai lựa chọn! ")

#=================== CHẠY ======================
while True:
    print("\n1. Đăng ký")
    print("2. Đăng nhập")
    print("0. Thoát")

    ch = input("Chọn: ")

    if ch == "1":
        register()
    elif ch == "2":
        if login():
            menu()
    elif ch =="0":
        break
