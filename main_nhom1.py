# TRỢ LÍ SỨC KHOẺ HỌC ĐƯỜNG - Nhóm 1

def nhip_tim_toi_da():
    tuoi = int(input("Nhập tuổi: "))
    print("Nhịp tim tối đa:", 220 - tuoi)

def kiem_tra_nhip_tim():
    tuoi = int(input("Nhập tuổi: "))
    nhip = int(input("Nhập nhịp tim: "))
    nguong = (220 - tuoi) * 80 / 100
    print("Ngưỡng an toàn:", nguong)
    if nhip <= nguong:
        print("An toàn")
    else:
        print("Quá sức")

def doc_lich_tap():
    s = input("Lịch tập (cách nhau dấu phẩy): ")
    ds = s.split(",")
    print("Số buổi tập:", len(ds))
    print(" - ".join(ds))

print("===== TRỢ LÍ SỨC KHOẺ HỌC ĐƯỜNG =====")
print("1. Tính nhịp tim tối đa")
print("2. Kiểm tra nhịp tim sau khi chạy")
print("3. Đọc lịch tập")
chon = input("Em chọn chức năng số: ")
if chon == "1":
    nhip_tim_toi_da()
elif chon == "2":
    kiem_tra_nhip_tim()
elif chon == "3":
    doc_lich_tap()
else:
    print("Không có chức năng này")
input("Nhấn Enter để thoát...")
