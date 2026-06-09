patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def menu():
    """Hiển thị menu"""
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
    print("1. Hiển thị danh sách bệnh nhân")
    print("2. Tiếp nhận bệnh nhân mới")
    print("3. Cập nhật chẩn đoán bệnh theo mã BN")
    print("4. Tìm kiếm và thống kê theo tên bệnh")
    print("5. Thoát chương trình")
    print("===========================================")

def check_gender(gender):
    """Kiểm tra giới tính hợp lệ"""
    gender = gender.strip().lower()
    return gender in ("nam", "nu")

def find_patient(patients, code):
    """Tìm vị trí bệnh nhân theo mã"""
    code = code.strip().upper()
    for i, patient in enumerate(patients):
        if patient[0] == code:
            return i
    return -1

def show_patients(patients):
    """Hiển thị danh sách bệnh nhân"""
    if not patients:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    for i, patient in enumerate(patients, start=1):
        print(f"{i}. Mã: {patient[0]} | Tên: {patient[1]} | Giới tính: {patient[2]} | Bệnh: {patient[3]}")

def add_new_patient(patients):
    """Tiếp nhận bệnh nhân mới"""
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    code = input("Nhập mã bệnh nhân: ").strip().upper()
    if not code:
        print("Mã bệnh nhân không được để trống!")
        return
    if find_patient(patients, code) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống!")
        return
    patient_name = input("Nhập tên bệnh nhân: ").strip().title()
    if not patient_name:
        print("Tên bệnh nhân không được để trống!")
        return
    while True:
        gender = input("Nhập giới tính (Nam/Nu): ")
        if check_gender(gender):
            gender = gender.strip().title()
            break
        print("Giới tính không hợp lệ, vui lòng nhập lại!")
    disease = input("Nhập chẩn đoán bệnh: ").strip().capitalize()
    if not disease:
        print("Chẩn đoán bệnh không được để trống!")
        return
    patients.append([code,patient_name,gender,disease])
    print("Tiếp nhận bệnh nhân thành công!")

def update_disease(patients):
    """Cập nhật chẩn đoán bệnh"""
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    code = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    if not code:
        print("Mã bệnh nhân không được để trống!")
        return
    index = find_patient(patients, code)
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {code}!")
        return
    print(f"Tìm thấy bệnh nhân: {patients[index][1]}")
    print(f"Chẩn đoán hiện tại: {patients[index][3]}")
    new_disease = input("Nhập chẩn đoán mới: ").strip().capitalize()
    if not new_disease:
        print("Chẩn đoán bệnh không được để trống!")
        return
    patients[index][3] = new_disease
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_disease(patients):
    """Tìm kiếm bệnh nhân theo tên bệnh"""
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    key = input("Nhập từ khóa tên bệnh: ").strip()
    if not key:
        print("Từ khóa tìm kiếm không được để trống!")
        return
    count = 0
    print("Kết quả tìm kiếm:")
    for patient in patients:
        if key.lower() in patient[3].lower():
            count += 1
            print(f"{count}. Mã: {patient[0]} | Tên: {patient[1]} | Giới tính: {patient[2]} | Bệnh: {patient[3]}")
    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
    print(f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{key}'.")
while True:
    menu()
    choice = input("Nhập lựa chọn của bạn: ").strip()
    match choice:
        case "1":
            show_patients(patients)
        case "2":
            add_new_patient(patients)
        case "3":
            update_disease(patients)
        case "4":
            search_disease(patients)
        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5!")