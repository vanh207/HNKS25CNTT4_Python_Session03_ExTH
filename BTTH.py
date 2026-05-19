LINE = "-"*67
while True:
    n = int(input("Vui lòng nhập số lượng nhân viên cần quản lý: "))
    for i in range (1, n+1, 1):
        ten_nhan_vien = input(f"Vui lòng nhập tên nhân viên thứ {i}: ")
        so_ngay_di_lam = int(input("Vui lòng nhập số ngày đi làm: "))
        

        print(LINE)
        print(
            f"Tên nhân viên: {ten_nhan_vien} \n"
            f"Số ngày đi làm: {so_ngay_di_lam} \n"
            f"{"Nhân viên chuyên cần tốt" if so_ngay_di_lam >= 20 else "Cần cải thiện chuyên cần"} \n\n"
        )
        print(LINE)
    while True:
        tiep_tuc = input("Tiếp tục ? (y or n): ")
        if(tiep_tuc.lower() not in ["y", "n"]):
            print("Bạn chỉ được nhập y - Yes và n - No !")
            continue
        if(tiep_tuc == "n"):
            print("Cảm ơn vì đã sử dụng !")
            quit()
        else:
            break 




    

