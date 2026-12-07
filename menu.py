while True:
    print("---------- MENU ----------")
    print("1. Nhap he so a , b")
    print("2. Tong 2 so")
    print("3. Tich 2 so")
    print("4. Thoat")

    choose = -1

    try:
        choose = int(input("Mời chọn chức năng:"))
        if choose < 1 or choose >4:
            print("Lua chon chuc nang tu 1 den 4")
    except:
        print("Phai nhap chuc nang la so")
        match choose:
            case 1:
                a = int(print("Nhap so nguyen a: "))
                b = int(print("Nhap so nguyen b: "))
            case 2:
                if a == 0 or b == 0:
                    print("Chau nhap a, b")
                else:
                    print(f"Tong cua {a} va {b} la: {a+b}")
            case 3:
                if a == 0 or b == 0:
                    print("Chua nhap a, b")
        