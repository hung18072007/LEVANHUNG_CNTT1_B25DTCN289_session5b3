""" 
Input 
Số lượng phòng học cần kiểm tra:int
Với mỗi phòng học, nhập vào 2 thông số
Số hàng ghế: int
Số ghế trên mỗi hàng:int
"""

""" 
Bẫy 1: Số lượng phòng <= 0Xử lý: In thông báo "Số lượng phòng học không hợp lệ"
    sau đó kết thúc chương trình ngay lập tức.
Bẫy 2: Số hàng hoặc số ghế của một phòng <=0.Xử lý:
     In thông báo "Dữ liệu phòng học không hợp lệ.
     Bỏ qua phòng này", sau đó dùng lệnh continue để bỏ qua việc in sơ đồ và chuyển ngay sang phòng tiếp theo.
Bẫy 3: Số hàng hoặc số ghế $> 10$ .Xử lý: In thông báo "Phòng quá lớn
 Dừng nhập dữ liệu", sau đó dùng lệnh break để dừng toàn bộ chương trình.

"""
room_count = int(input("Nhập số lượng phòng học: "))

if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")

else:
    for i in range(1, room_count + 1):
        print("\n--- Phòng số:", i, "---")
        
        row_count = int(input("Nhập số hàng ghế: "))
        seat_count = int(input("Nhập số ghế mỗi hàng: "))
        
        if row_count <= 0 or seat_count <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        if row_count > 10 or seat_count > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break 
            1
        print("Sơ đồ chỗ ngồi:")
        for r in range(row_count):  
            for s in range(seat_count):  
                print("*", end="")       
            print()                      