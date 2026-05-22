# Câu 1 

inventory_quantity = int(input("Nhập vào số lượng tồn kho : "))
if inventory_quantity >= 50 :
    print("Tình trạng : Hàng đầy kho")
elif inventory_quantity>=10 :
    print("Tình trạng : Mức an toàn")
else:
    print("Tình trạng : Sắp hết hàng, cần báo cáo nhập thêm")