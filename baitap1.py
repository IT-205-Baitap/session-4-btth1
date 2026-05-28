total_amount = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

if total_amount >= 500000:
    discount = total_amount * 10 // 100
else:
    discount = 0

final_payment = total_amount - discount

print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print("Số tiền được giảm giá:", discount, "VND")
print("Tổng tiền khách phải trả:", final_payment, "VND")