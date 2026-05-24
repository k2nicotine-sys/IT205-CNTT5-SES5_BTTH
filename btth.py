print('--- Hệ thống quản lý nhân sự ---')

while True:
    total_employee = int(input('Nhập số lượng nhân viên: '))

    if total_employee <= 0:
        print('Số lượng không hợp lệ, vui lòng nhập lại')
    else:
        break
for i in range(total_employee):

    print('\nNhập thông tin nhân viên thứ', i + 1)

    employee_name = input('Nhập tên nhân viên: ')
    working_days = int(input('Nhập số ngày làm: '))

    if working_days < 0 or working_days > 22:
        print('Dữ liệu không hợp lệ')
        continue

    if working_days == 0:
        print('Nhân viên nghỉ toàn bộ tháng')
        continue

    print(employee_name + ': ', end='')
    for j in range(working_days):
        print('*', end='')
    print()

    if working_days >= 18:
        print('Làm việc chăm chỉ')
    elif working_days < 10:
        print('Làm việc ít')
    else:
        print('Làm việc bình thường')