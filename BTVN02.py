""" 
- vì đoạn new_prescription = old_prescription không tạo ra list mới mà chỉ tạo thêm một biến mới cùng chiếu tới cùng một list
- để thực sự tạo ra một "bản sao" (copy) độc lập của List mà không ảnh hưởng đến List gốc, ta có thể dùng copy(), slicing() hoặc list()
- do replace không thay đổi chuỗi gốc, mà chỉ tạo ra chuỗi mới rồi trả về
"""

# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# Hàm tạo và cập nhật đơn thuốc cho ngày mới
def update_prescription(old_prescription):
    # Lập trình viên cố gắng sao chép đơn thuốc sang ngày mới
    new_prescription = old_prescription.copy()
    # Cố gắng đổi tên thuốc ở vị trí đầu tiên (index 0) từ Panadol thành Paracetamol
    new_prescription[0]=new_prescription[0].replace("Panadol", "Paracetamol")
    # Thêm thuốc mới cho ngày hôm nay
    new_prescription.append("Oresol")
    return new_prescription
    
# Hệ thống chạy cấp thuốc cho ngày hôm nay
today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)