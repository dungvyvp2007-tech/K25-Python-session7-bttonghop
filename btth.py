raw_input = "   nGuyen vaN aN  ;  2004   "
parts = raw_input.split("; ")
while True: 
    print('\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====')
    print('1. Hiển thị chuỗi dữ liệu gốc')
    print('2. Chuẩn hóa Họ tên và tính Tuổi')
    print('3. Tạo Mã ID và Email tự động')
    print('4. Thoát chương trình')
    print('=======================================')

    choice = input('Nhập lựa chọn của bạn (1-4): ').strip()
    print()
    if choice not in ["1","2","3","4",]:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
    elif choice == "1":
        print(f'Chuỗi dữ liệu gốc hiện tại: {raw_input}')
    elif choice == "2":
        name = parts[0].strip().title()
        year_birth = parts[1].strip()

        age = 2026 - int(year_birth)

        print('[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]: ')
        print(f'- Họ và tên: {name}')
        print(f'- Tuổi hiện tại: {age} tuổi')
    elif choice == "3":
        name = parts[0].strip().title()
        year_birth = parts[1].strip()

        name_list = name.split()
        surname = name_list[0]
        middle_name = name_list[1]
        main_name = name_list[2]

        year = year_birth[-2:]
        id = f'{main_name}{year}'

        first_name = surname[0]
        second_name = middle_name[0:1]
        
        email = f'{first_name}{second_name}{main_name}@company.com'

        print('======================================')
        print('           THẺ THÀNH VIÊN MỚI         ')
        print('======================================')
        print(f'Họ và tên       : {name.title()}')
        print(f'Mã ID           : {id.upper()}')
        print(f'Email           : {email.lower()}')
        print('======================================')


    elif choice == "4":
        print('Chương trình đã dừng')
        break
