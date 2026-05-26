'''

patient_name str
patient_age	int
spo2_level	int
heart_rate	int
has_insurance bool

START
    INPUT patient_name, patient_age, spo2_level, heart_rate, input_insurance từ CLI
    VALIDATE

     input_insurance về dạng boolean (True nếu là 'yes', False nếu là 'no')

    IF spo2_level < 90 HOẶC heart_rate > 120 THÌ
        triage_status = "ĐỎ (Cấp cứu khẩn - Di chuyển ngay vào phòng hồi sức)"
    ELIF (90 <= spo2_level <= 95) HOẶC (100 <= heart_rate <= 120) THÌ
        triage_status = "VÀNG (Theo dõi sát - Di chuyển tới khu vực ưu tiên)"
    ELSE
        triage_status = "XANH (Khám thường - Chờ gọi số theo quy trình)"

    IF patient_age < 6 HOẶC patient_age >= 80 THÌ
        fee_amount = 0 (Miễn phí)
    ELIF has_insurance ĐỒNG NHẤT True THÌ
        fee_amount = 250000 (Giảm 50%)
    ELSE
        fee_amount = 500000 (Thu 100%)

    HIỂN THỊ Phiếu Khám Bệnh Điện Tử
    HIỂN THỊ Hệ thống Log (Tên biến + Kiểu dữ liệu)
END

'''
def run_smart_triage_kiosk():
    print("=========================================================")
    print("       KIOSK PHÂN LUỒNG THÔNG MINH - HỆ THỐNG ĐIỀU DƯỠNG SỐ       ")
    print("            BỆNH VIỆN ĐA KHOA \"SỨC KHỎE VÀNG\"            ")
    print("=========================================================\n")

    patient_name = input("1. Nhập họ và tên bệnh nhân (Ví dụ: Nguyễn Văn A): ").strip()
    if patient_name == "":
        patient_name = "ẨN DANH (UNKNOWN)"

    try:
        patient_age = int(input("2. Nhập tuổi bệnh nhân (Ví dụ: 28): "))
    except ValueError:
        print("\n[LỖI]: Tuổi nhập vào phải là số nguyên! Hệ thống tự động thiết lập mặc định: 30 tuổi.")
        patient_age = 30

    try:
        spo2_level = int(input("3. Nhập nồng độ oxy trong máu SpO2 (%) (Ví dụ: 98): "))
    except ValueError:
        print("\n[LỖI]: Chỉ số SpO2 phải là số nguyên! Hệ thống tự động thiết lập mặc định: 98%.")
        spo2_level = 98

    try:
        heart_rate = int(input("4. Nhập nhịp tim của bệnh nhân (Nhịp/phút) (Ví dụ: 80): "))
    except ValueError:
        print("\n[LỖI]: Nhịp tim phải là số nguyên! Hệ thống tự động thiết lập mặc định: 80 nhịp/phút.")
        heart_rate = 80

    input_insurance = input("5. Bạn có thẻ Bảo hiểm Y tế không? (Vui lòng chỉ gõ 'yes' hoặc 'no'): ").strip().lower()

    if input_insurance == 'yes':
        has_insurance = True
    else:
        has_insurance = False

    if spo2_level < 90 or heart_rate > 120:
        triage_status = "BÁO ĐỘNG ĐỎ (Cấp cứu khẩn - Chuyển ngay vào phòng hồi sức cấp cứu)"
    elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
        triage_status = "BÁO ĐỘNG VÀNG (Theo dõi sát - Di chuyển tới phòng khám ưu tiên)"
    else:
        triage_status = "XANH (Khám thường - Vui lòng lấy số thứ tự và đợi tại sảnh)"

    BASE_FEE = 500000

    if patient_age < 6 or patient_age >= 80:
        fee_amount = 0
        fee_note = "Miễn phí 100% viện phí khám cơ bản (Đối tượng ưu tiên: Trẻ em <6t hoặc Người già >=80t)"
    elif has_insurance:
        fee_amount = int(BASE_FEE * 0.5)
        fee_note = "Giảm 50% viện phí khám cơ bản (Đối tượng có thẻ Bảo hiểm Y tế)"
    else:
        fee_amount = BASE_FEE
        fee_note = "Thu 100% viện phí (Đối tượng không áp dụng miễn giảm)"

    print("\n" + "#" * 55)
    print("               PHIẾU KHÁM BỆNH ĐIỆN TỬ               ")
    print("#" * 55)
    print(f" Bệnh nhân  : {patient_name.upper()}")
    print(f" Tuổi       : {patient_age} tuổi")
    print(f" Sinh hiệu  : SpO2: {spo2_level}% | Nhịp tim: {heart_rate} nhịp/phút")
    print(f" Phân luồng : {triage_status}")
    print("-" * 55)
    print(f" Số tiền tạm ứng viện phí: {fee_amount:,} VNĐ")
    print(f" Chi tiết   : {fee_note}")
    print("#" * 55 + "\n")

    print("=" * 20 + " SYSTEM DEBUG LOGS " + "=" * 20)
    print(f" Variable [patient_name]  : Value = '{patient_name}', Type = {type(patient_name)}")
    print(f" Variable [patient_age]   : Value = {patient_age}, Type = {type(patient_age)}")
    print(f" Variable [spo2_level]    : Value = {spo2_level}, Type = {type(spo2_level)}")
    print(f" Variable [heart_rate]    : Value = {heart_rate}, Type = {type(heart_rate)}")
    print(f" Variable [has_insurance] : Value = {has_insurance}, Type = {type(has_insurance)}")
    print(f" Variable [triage_status] : Value = '{triage_status}', Type = {type(triage_status)}")
    print(f" Variable [fee_amount]    : Value = {fee_amount}, Type = {type(fee_amount)}")
    print("=" * 59)


if __name__ == "__main__":
    run_smart_triage_kiosk()