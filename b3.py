# (1) Phân tích và thiết kế giải pháp (Bắt buộc)
# Phân tích Input/Output: Xác định rõ dữ liệu đầu vào (kiểu dữ liệu), dữ liệu đầu ra mong đợi.
# input: raw_data(str), menu(int), user(str), raw_data_list, raw_data_employee
# output: cn1: hiện raw_data, cn2 chuẩn hóa dữ liệu hiện id, tên, phòng ban, số điện thoại
# cn3: tìm nhân viên theo id, cn4 thoát chương trình
# Đề xuất giải pháp: Cách sử dụng các hàm, phương thức hợp lệ, kiểm tra dữ liệu hợp lệ và các bước thực hiện chương trình.
# split(): cắt chuỗi, strip(): xóa khoảng trắng đầu cuối, lower(): chuỗi thành chữ thường
# upper(): chuỗi thành chữ hoa, title(): viết hoa chữ cái đầu từng từ, replace(): thay thế, 
# isdigit(): kiểm tra có phải số không
# kiểm tra nhập menu, kiểm tra số điện thoại, kiểm tra tìm kiếm id
# Thiết kế thuật toán: Viết Pseudocode hoặc mô tả luồng chương trình.
# tạo chuỗi raw_data -> hiện menu bằng while True -> cho nhập lựa chọn menu -> dùng match case để xử lý chức năng
# 1: in dữ liệu gốc, 2: tách danh sách nhân viên split('|') -> duyệt từng nhân viên ->
# tách từng trường thông tin split(';') -> chuẩn hóa id, name, department, phone -> in kq
# 3: nhập id cần tìm -> chuẩn hóa id đầu vào -> duyệt danh sách nhân viên -> chuẩn hóa id trong dữ liệu
# -> trùng: in thông tin và dừng vòng lặp, không tìm thấy -> in thông báo
# 4: thoát chương trình.    nếu lựa chọn sai menu -> in thông báo

# (2) Triển khai code
# Viết source code Python hoàn chỉnh.
# Xử lý các Edge cases đã nêu ở trên.
# Code phải sạch sẽ, dễ đọc, sử dụng snake_case cho tên biến và có comment. Chạy mượt mà với cả trường hợp hợp lệ và không hợp lệ.

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print('===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====')
    print('1. Hiển thị chuỗi dữ liệu gốc')
    print('2. Chuẩn hóa dữ liệu và in báo cáo')
    print('3. Tìm kiếm nhân viên theo mã ID')
    print('4. Thoát chương trình')

    menu = int(input('Nhập lựa chọn: '))

    match menu:
        case 1:
            print(raw_data)

            print()
        case 2:
            raw_data_list = raw_data.split('|')
            for i in raw_data_list:
                raw_data_employee = i.split(';')
                id = raw_data_employee[0].lower().strip()
                name = raw_data_employee[1].title().strip()
                department = raw_data_employee[3].upper().strip()
                phone = raw_data_employee[2].replace('-', '').strip()
                if(phone.isdigit()):
                    phone = '******' + phone[6:] 
                else:
                    phone = 'Invalid Format'
                print(f'{id} | {name} | {phone} | {department}')

            print()
        case 3:
            user = input('Nhập id nhân viên cần tìm: ').lower().strip()
            
            is_check = False

            raw_data_list = raw_data.split('|')
            for i in raw_data_list:
                raw_data_employee = i.split(';')
                id = raw_data_employee[0].lower().strip()
                name = raw_data_employee[1].title().strip()
                department = raw_data_employee[3].upper().strip()
                phone = raw_data_employee[2].replace('-', '').strip()
                if(phone.isdigit()):
                    phone = '******' + phone[6:] 
                else:
                    phone = 'Invalid Format'
            
                if (user == id):
                    print(f'{id} | {name} | {phone} | {department}')
                    is_check = True
                    break

            if (not is_check):
                print('Không tìm thấy nhân viên')

            print()
        case 4:
            print('Thoát chương trình')
            break
        case _:
            print('Lựa chọn không hợp lệ, vui lòng nhập lại!')