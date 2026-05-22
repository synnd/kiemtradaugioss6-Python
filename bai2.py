defective_goods= 0;

while True:
    input_defective_goods= int(input("Nhập số lượng hàng lỗi(Nhập -1 để dừng) : "))
    
    
    if input_defective_goods == -1:
        print("Đã thống kê xong!!!")
        break
    elif input_defective_goods < 0:
        print("Không được nhập số âm, chỉ nhập -1 để thoát ")
        
    else :
        defective_goods += input_defective_goods
print(f"Tổng số hàng lỗi thu hồi trong ngày là : {defective_goods}")