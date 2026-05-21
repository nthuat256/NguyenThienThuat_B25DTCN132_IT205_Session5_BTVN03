# input các biến room_count,row_count,seat_count đều là int
# output in ra dấu *

# B1 Nhập số lượng phòng học.
# B2 Kiểm tra số lượng phòng
# Nếu ≤ 0 → báo lỗi và dừng chương trình.
# B3 Dùng vòng lặp for để xử lý từng phòng học.
# B4 Với mỗi phòng nhập số hàng nhập số ghế
# B5 kiểm tra dữ liệu nếu ≤ 0 báo lỗi
# continue để bỏ qua phòng hiện tại
# Nếu > 10 báo lỗi
# break để dừng chương trình
# B6
# Nếu dữ liệu hợp lệ dùng vòng lặp lồng nhau để in sơ đồ ghế.

room_count = int(input("Nhập số lượng phòng học: "))

if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")

else:

    for room in range(1, room_count + 1):

        print(f"\n--- Phòng học {room} ---")

        row_count = int(input("Nhập số hàng ghế: "))
        seat_count = int(input("Nhập số ghế mỗi hàng: "))

        if row_count <= 0 or seat_count <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        if row_count > 10 or seat_count > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        print("Sơ đồ chỗ ngồi:")

        for row in range(row_count):
            print("*" * seat_count)