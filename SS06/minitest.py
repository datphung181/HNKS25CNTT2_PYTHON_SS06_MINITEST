# Câu 1:
price = float(input('Nhập đơn giá sản phẩm: '))
while price < 0:
    print('Đơn giá không hợp lệ, Vui lòng nhập lại')
    price = float(input('Nhập đơn giá sản phẩm: '))


quantity = int(input('Nhập số lượng sản phẩm muốn mua: '))
while quantity < 0:
    print('số lượng sản phẩm không hợp lệ, Vui lòng nhập lại')
    quantity = int(input('Nhập số lượng sản phẩm muốn mua: '))

total_price = price * quantity

if total_price >= 1000000:
    total_price *= 0.9
else: 
    total_price = total_price

print(f'Tổng số tiền cần thanh toán là: {total_price}')


# Câu 2:
password = 123456
count = 3
current_attempt = 1
user_password = 0

while current_attempt <= count and user_password != password:
    user_password = int(input('Nhập mật khẩu của bạn: '))
    
    if user_password != password and current_attempt <= count:
        print('Mật khẩu sai, vui lòng nhập lại!')
    current_attempt += 1
    
if user_password == password:
    print('Đăng nhập thành công!')
else:
    print('Tài khoản đã bị khóa!')


# Câu 3
total_box = 0
total_quantity = 0

while True:
    qty_box = int(input('Nhập số lượng sản phẩm của thùng (nhập 0 để thoát): '))

    if qty_box < 0:
        print('Số lượng không hợp lệ, bỏ qua thùng này!')
        continue

    if qty_box == 0:
        break

    total_quantity += qty_box
    total_box += 1

print(f'Tổng số thùng hàng hợp lệ đã đếm: {total_box}')
print(f'Tổng số lượng sản phẩm thu được: {total_quantity}')