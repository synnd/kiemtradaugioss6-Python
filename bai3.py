ton_kho = 100
while True:
    export_quantity = int(input("Nhập số lượng muốn xuất: "))
    while export_quantity < 0 :
        print("Không được nhập số âm !")
        export_quantity = int(input("Nhập số lượng muốn xuất: "))
    while  export_quantity > ton_kho:
        print("Kho không đủ hàng")
        export_quantity = int(input("Nhập số lượng muốn xuất: "))
    if 0 <= export_quantity <=100: 
        ton_kho-= export_quantity
        print("Xuấy kho thành công!!!")
        print(f"Tồn kho còn lại : {ton_kho}")
        break

        