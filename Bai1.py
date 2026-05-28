'''
 Phân Tích
biến total_budget = 0

Khi chạy vòng lặp for employee_number in range(1, 4) sẽ lặp lại 3 lần 

employee_number = 1:
reset total_budget = 0 
total_budget = 0

Nhập: salary = 5000000
total_budget = 0 + 5000000 = 5000000

employee_number = 2:
reset total_budget = 0 

nhập như number 1

Nhập : salary = 4000000.

total_budget = 0 + 4000000 = 4000000.

employee_number = 3:

reset total_budget = 0 

Nhập lương: salary = 6000000.

total_budget = 0 + 6000000 = 6000000.

Kết luận:
Do biến total_budget mỗi lần thêm mới nv lại reset về 0 thế nên sẽ chỉ lấy số tiền nv ở cuối

Để cộng dồn qua từng vòng lặp biến phải được khởi tạo bên ngoài


'''

total_budget = 0

for employee_number in range(1, 4):
    print("Dang xu ly nhan vien so", employee_number)

    salary = int(input("  Nhap muc luong (VND): "))
    
    total_budget = total_budget + salary
print("ket qua:", total_budget, "VND")