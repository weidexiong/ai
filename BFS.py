# Đồ thị được biểu diễn bằng danh sách kề.
# Mỗi khóa là một đỉnh, danh sách bên cạnh là các đỉnh kề có thể đi tới.
dict = {
    "A": ["B", "N", "C"],
    "B": ["E", "F"],
    "N": ["P"],
    "C": ["G"],
    "E": ["H"],
    "F": [],
    "P": ["K"],
    "G": ["D", "M"],
    "H": [],
    "K": [],
    "D": [],
    "M": []
}


# Tái tạo và in đường đi sau khi BFS tìm thấy đích.
def xuat_duong_di(start, finish, CHA):
    # Lưu các đỉnh trên đường đi.
    duong_di = []

    # Bắt đầu truy vết từ đỉnh đích.
    dinh_hien_tai = finish

    # Dùng cha của từng đỉnh để truy ngược từ finish về start.
    while dinh_hien_tai != start:
        duong_di.append(dinh_hien_tai)
        dinh_hien_tai = CHA[dinh_hien_tai]

    # Thêm đỉnh xuất phát vào đường đi.
    duong_di.append(start)

    # Đảo ngược vì đường đi hiện đang được lưu theo chiều từ finish về start.
    duong_di.reverse()

    print("Duong di tu", start, "toi", finish, ":", duong_di)


# Thuật toán tìm kiếm theo chiều rộng (BFS).
def bfs(graph, start, finish):

    # MO là hàng đợi chứa các đỉnh đang chờ xét.
    MO = []

    # DONG lưu các đỉnh đã được xét.
    DONG = []

    # CHA lưu cha của mỗi đỉnh để truy vết đường đi.
    CHA = {}

    # Thêm đỉnh xuất phát vào hàng đợi để bắt đầu BFS.
    MO.append(start)

    # Tiếp tục duyệt khi hàng đợi còn đỉnh.
    while MO:
        # Lấy đỉnh đầu hàng đợi ra xét.
        # pop(0) thực hiện cơ chế FIFO — vào trước ra trước.
        n = MO.pop(0)

        # Kiểm tra xem đỉnh hiện tại có phải đỉnh đích hay không.
        if n in finish:
            print("Tim thay dich:", n)

            # Dùng bảng CHA để truy ngược và in đường đi.
            xuat_duong_di(start, n, CHA)
            return True

        # Đánh dấu đỉnh hiện tại đã được xét.
        DONG.append(n)

        # Duyệt lần lượt các đỉnh kề theo thứ tự trong danh sách.
        for v in graph.get(n, []):
            # Chỉ thêm đỉnh kề chưa xét và chưa nằm trong hàng đợi.
            if v not in DONG and v not in MO:
                MO.append(v)

                # Ghi cha của đỉnh con nếu chưa được ghi.
                if v not in CHA:
                    CHA[v] = n

    # Không còn đỉnh để xét và không tìm thấy đích.
    return False


# Chương trình chính.
# Đỉnh xuất phát là A, đỉnh đích là F.
start = "A"
finish = ["F"]

print("THUAT TOAN TIM KIEM BFS")
print("Diem bat dau:", start)
print("Diem dich:", finish)

# Gọi BFS và thông báo nếu không tìm thấy đường đi.
if bfs(dict, start, finish) == False:
    print("Khong tim thay duong di!")
