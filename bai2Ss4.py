# Khởi tạo các biến chứa dữ liệu
tong_doanh_thu = 0
ngay_dat_muc_tieu = 0

# Vòng lặp chạy 7 ngày
for i in range(1, 8):
    # Nhập doanh thu từng ngày và ép kiểu về số nguyên
    doanh_thu_ngay = int(input(f"Nhập doanh thu Ngày {i}: "))
    
    # Cộng dồn doanh thu ngày đó vào tổng cả tuần
    tong_doanh_thu = tong_doanh_thu + doanh_thu_ngay
    
    # Kiểm tra xem ngày đó có đạt mục tiêu >= 5 triệu không
    if doanh_thu_ngay >= 5000000:
        # Nếu đạt, tăng biến đếm lên 1
        ngay_dat_muc_tieu = ngay_dat_muc_tieu + 1

# Tính toán doanh thu trung bình (ép kiểu int để gọt bỏ phần thập phân)
doanh_thu_trung_binh = int(tong_doanh_thu / 7)

#  báo cáo ra màn hình
print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần: {tong_doanh_thu} VND")
print(f"Doanh thu trung bình mỗi ngày: {doanh_thu_trung_binh} VND")
print(f"Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND): {ngay_dat_muc_tieu} ngày")