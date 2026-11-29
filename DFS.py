
# Đồ thị được biểu diễn bằng danh sách kề.
# Mỗi khóa là một đỉnh, danh sách bên cạnh là các đỉnh kề có thể đi tới.
dict = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "G"],
    "D": ["H", "E"],
    "E": [],
    "F": [],
    "G": [],
    "H": []
}


# Tái tạo và in đường đi sau khi DFS tìm thấy đích.
def xuat_duong_di(start, finish, father):
    # Lưu các đỉnh trên đường đi.
    duong_di = []

    # Bắt đầu truy vết từ đỉnh đích.
    dinh_hien_tai = finish

    # Dùng cha của từng đỉnh để truy ngược từ finish về start.
    while dinh_hien_tai != start:
        duong_di.append(dinh_hien_tai)
        dinh_hien_tai = father[dinh_hien_tai]

    # Thêm đỉnh xuất phát vào đường đi.
    duong_di.append(start)

    # Đảo ngược vì đường đi hiện đang được lưu theo chiều từ finish về start.
    duong_di.reverse()

    print("Duong di tu {} toi {}: {}".format(
        start, finish, duong_di))


# Thuật toán tìm kiếm theo chiều sâu (DFS).
def dfs(graph, start, finish):
    # MO là ngăn xếp chứa các đỉnh đang chờ xét.
    MO = []

    # DONG lưu các đỉnh đã được xét.
    DONG = []

    # CHA lưu cha của mỗi đỉnh để truy vết đường đi.
    CHA = {}

    # Thêm đỉnh xuất phát vào ngăn xếp để bắt đầu DFS.
    MO.append(start)

    # Tiếp tục duyệt khi ngăn xếp còn đỉnh.
    while MO:
        # Lấy đỉnh cuối cùng trong ngăn xếp ra xét.
        n = MO.pop()

        # Bỏ qua đỉnh đã được xét để tránh xét trùng.
        if n in DONG:
            continue

        print("Xet dinh:", n)

        # Kiểm tra xem đỉnh hiện tại có phải một trong các đích hay không.
        if n in finish:
            print("Tim thay dich:", n)

            # Dùng bảng CHA để truy ngược và in đường đi.
            xuat_duong_di(start, n, CHA)
            return True

        # Đánh dấu đỉnh hiện tại đã được xét.
        DONG.append(n)

        # Duyệt ngược danh sách kề để các đỉnh con được lấy ra đúng thứ tự.
        for v in reversed(graph.get(n, [])):
            # Chỉ thêm đỉnh con chưa xét và chưa nằm trong ngăn xếp.
            if v not in DONG and v not in MO:
                MO.append(v)

                # Ghi cha của đỉnh con nếu chưa được ghi.
                if v not in CHA:
                    CHA[v] = n

    # Không còn đỉnh để xét và không tìm thấy đích.
    return False


# Chương trình chính.
# Đỉnh xuất phát là A, các đỉnh đích có thể là G hoặc H.
start = "A"
finish = ["G", "H"]

print("Dung DFS")

# Gọi DFS và thông báo nếu không tìm thấy đường đi.
if dfs(dict, start, finish) == False:
    print("Khong tim thay duong di!")
