cases = int(input("Nhập số lượng hóa đơn trong ca: "))
max_price = 0
min_price = 999999999999999999999999999999999999999999999

for i in range (1, cases + 1):
    price = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))

    if max_price < price:
        max_price = price
    if min_price > price:
        min_price = price
    
print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {max_price}")
print(f"Hóa đơn có giá trị thấp nhất: {min_price}")