student_records = [
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    }
]

def display_menu():
    print("""
===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY =====
1. Hiển thị sao kê điểm số
2. Đổi điểm lấy phần thưởng
3. Phúc khảo bài thi
4. Kích hoạt hệ số nhân điểm
5. Chấm bài
6. Thoát chương trình
=====================================================
""")

def find_student(records, student_id):

    student_id = student_id.strip().upper()

    for index, student in enumerate(records):

        if student["student_id"] == student_id:
            return index

    return -1

def validate_positive_int(text):

    while True:

        try:

            value = int(input(text))

            if value > 0:
                return value

            print(
                "Vui lòng nhập số nguyên dương!"
            )

        except ValueError:

            print(
                "Dữ liệu không hợp lệ!"
            )

def validate_multiplier():

    while True:

        try:

            value = float(
                input(
                    "Nhập hệ số nhân mới (1.0 - 3.0): "
                )
            )

            if 1 <= value <= 3:
                return value

            print(
                "Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0"
            )

        except ValueError:

            print(
                "Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0"
            )

def get_status(points):

    if points < 500:
        return "Cần tích lũy thêm"

    elif points <= 1500:
        return "Thành viên tiềm năng"

    return "Thành viên ưu tú"

def display_statements(records):

    print("\n--- SAO KÊ ĐIỂM SỐ ---")

    for i, student in enumerate(records, start=1):

        print(
            f"{i}. "
            f"Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"Hiện có: {student['current_points']} | "
            f"Đã tiêu: {student['spent_points']} | "
            f"Hoàn trả: {student['refunded_points']} | "
            f"Hệ số: x{student['multiplier']} | "
            f"Trạng thái: {get_status(student['current_points'])}"
        )

def redeem_rewards(records):

    student_id = input(
        "Nhập mã học viên đổi quà: "
    )

    index = find_student(
        records,
        student_id
    )

    if index == -1:

        print(
            "Không tìm thấy hồ sơ học viên!"
        )

        return

    amount = validate_positive_int(
        "Nhập số điểm cần tiêu: "
    )

    if amount > records[index]["current_points"]:

        print(
            "Số dư điểm không đủ để thực hiện giao dịch!"
        )

        return

    records[index]["current_points"] -= amount

    records[index]["spent_points"] += amount

    print(
        f">> Giao dịch thành công! "
        f"'{records[index]['name']}' "
        f"đã tiêu {amount} điểm."
    )

def appeal_score(records):

    student_id = input(
        "Nhập mã học viên cần phúc khảo: "
    )

    index = find_student(
        records,
        student_id
    )

    if index == -1:

        print(
            "Không tìm thấy hồ sơ học viên!"
        )

        return

    amount = validate_positive_int(
        "Nhập số điểm hoàn lại: "
    )

    if amount > records[index]["spent_points"]:

        print(
            "Không thể hoàn số điểm lớn hơn tổng điểm đã tiêu!"
        )

        return

    records[index]["spent_points"] -= amount

    records[index]["current_points"] += amount

    records[index]["refunded_points"] += amount

    print(
        "Hoàn điểm thành công!"
    )

def activate_multiplier(records):

    student_id = input(
        "Nhập mã học viên nhận hệ số: "
    )

    index = find_student(
        records,
        student_id
    )

    if index == -1:

        print(
            "Không tìm thấy hồ sơ học viên!"
        )

        return

    multiplier = validate_multiplier()

    records[index]["multiplier"] = multiplier

    print(
        f">> Đã kích hoạt hệ số "
        f"x{multiplier}"
    )

def grade_assignment(records):

    student_id = input(
        "Nhập mã học viên vừa nộp bài: "
    )

    index = find_student(
        records,
        student_id
    )

    if index == -1:

        print(
            "Không tìm thấy hồ sơ học viên!"
        )

        return

    score = validate_positive_int(
        "Nhập số điểm gốc đạt được: "
    )

    multi = records[index]["multiplier"]

    received = score * multi

    records[index]["current_points"] += received

    print(
        f"Hệ số hiện tại x{multi}"
    )

    print(
        f"Điểm thực nhận: {received}"
    )

def main():

    while True:

        display_menu()

        choice = input(
            "Chọn chức năng: "
        )

        match choice:

            case "1":
                display_statements(
                    student_records
                )

            case "2":
                redeem_rewards(
                    student_records
                )

            case "3":
                appeal_score(
                    student_records
                )

            case "4":
                activate_multiplier(
                    student_records
                )

            case "5":
                grade_assignment(
                    student_records
                )

            case "6":

                print(
                    "Tạm biệt!"
                )

                break

            case _:

                print(
                    "Lựa chọn không hợp lệ!"
                )

main()