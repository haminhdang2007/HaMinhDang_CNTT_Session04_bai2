tong = 0
dem = 0
for i in range(1, 8):
    dt = int(input("Nhap doanh thu ngay " + str(i) + ": "))
    tong = tong + dt
    if dt >= 5000000:
        dem = dem + 1
tb = tong / 7
print("Tong doanh thu ca tuan:", tong)
print("doanh thu trung binh moi ngay:", tb)
print("So ngay dat doanh thu muc tieu >= 5tr:", dem)