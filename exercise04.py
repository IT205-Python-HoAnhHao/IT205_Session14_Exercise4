student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]


def calculate_average(student):
    return (student["math"] + student["physics"] + student["chemistry"]) / 3


def get_rank(average):
    if average >= 8.0:
        return "Giỏi"
    elif average >= 6.5:
        return "Khá"
    elif average >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"


def find_student(records, student_id):
    for i, s in enumerate(records):
        if s["student_id"] == student_id:
            return i
    return -1


def validate_score(score_input):
    try:
        score = float(score_input)
        if 0 <= score <= 10:
            return score
        return None
    except ValueError:
        return None


def display_grades(records):
    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    for i, s in enumerate(records):
        avg = calculate_average(s)
        rank = get_rank(avg)
        print(
            f"{i + 1}. [{s['student_id']}] {s['name']:<14} | "
            f"Toán: {s['math']} | Lý: {s['physics']} | Hóa: {s['chemistry']} | "
            f"ĐTB: {avg:.2f} - {rank}"
        )
    print("---------------------------")


def update_student_score(records):
    print("\n--- CẬP NHẬT ĐIỂM THI ---")
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()

    index = find_student(records, student_id)
    if index == -1:
        print(f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!")
        return

    student = records[index]
    print(f"Tìm thấy: {student['name']}")

    subject_map = {"1": "math", "2": "physics", "3": "chemistry"}
    subject_label = {"math": "Toán", "physics": "Lý", "chemistry": "Hóa"}

    while True:
        choice = input("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ").strip()
        if choice in subject_map:
            subject_key = subject_map[choice]
            break
        print("Lựa chọn không hợp lệ, vui lòng nhập 1, 2 hoặc 3!")

    while True:
        score_input = input("Nhập điểm mới: ").strip()
        score = validate_score(score_input)
        if score is not None:
            student[subject_key] = score
            print(f"Đã cập nhật điểm {subject_label[subject_key]} của sinh viên '{student['name']}' thành {score}.")
            break
        print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")


def generate_report(records):
    print("\n--- BÁO CÁO HỌC VỤ ---")
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total = len(records)
    passed = 0
    failed = 0

    for s in records:
        avg = calculate_average(s)
        if avg >= 5.0:
            passed += 1
        else:
            failed += 1

    passed_pct = (passed / total) * 100
    failed_pct = (failed / total) * 100

    print(f"Tổng số sinh viên: {total}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {passed} sinh viên (Chiếm {passed_pct:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {failed} sinh viên (Chiếm {failed_pct:.2f}%)")
    print("----------------------")


def find_valedictorian(records):
    print("\n--- VINH DANH THỦ KHOA ---")
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    best = records[0]
    best_avg = calculate_average(best)

    for s in records[1:]:
        avg = calculate_average(s)
        if avg > best_avg:
            best = s
            best_avg = avg

    print(f"Sinh viên: {best['name']} (Mã: {best['student_id']})")
    print(f"Điểm Trung Bình: {best_avg:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("--------------------------")

def main():
    menu_items = [
        "1. Xem bảng điểm và học lực",
        "2. Cập nhật điểm thi sinh viên",
        "3. Báo cáo thống kê (Đỗ/Trượt)",
        "4. Tìm sinh viên Thủ khoa",
        "5. Thoát chương trình"
    ]

    title = "HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY"
    border_width = max(len(title), max(len(item) for item in menu_items)) + 4

    while True:
        print("\n" + "=" * border_width)
        print(title.center(border_width))
        print("=" * border_width)
        for item in menu_items:
            print(item)
        print("=" * border_width)

        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                display_grades(student_records)
            case "2":
                update_student_score(student_records)
            case "3":
                generate_report(student_records)
            case "4":
                find_valedictorian(student_records)
            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")


main()