original_price = float(input("Nhập tổng tiền hóa đơn ban đầu: "))
discount_price = 0
if original_price > 500000:
    discount_price = original_price * 0.1
    original_price = original_price * 0.9


print("---HÓA ĐƠN THANH TOÁN RIKKEI STORE---")
print(f"số tiền được giảm giá: {discount_price} VND")
print(f"Tổng tiền khách phải trả: {original_price} VND")

