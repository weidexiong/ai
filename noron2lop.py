import numpy as np

# ================= THAY ĐỀ BÀI Ở ĐÂY =================
X = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])
Y = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])

W = np.zeros((X.shape[1], 2))  # Ma trận (số cột X) x (2 nơ-ron)
b = np.zeros(2)                # 2 giá trị ngưỡng cho 2 nơ-ron
lr = 0.1
epochs = 20

x_moi = np.array([1, 0])
# =====================================================

for epoch in range(epochs):
    co_loi = False
    for xi, yi in zip(X, Y):
        z = np.dot(xi, W) + b
        y_pred = np.where(z >= 0, 1, 0)
        error = yi - y_pred
        if np.any(error != 0):
            W = W + lr * np.outer(xi, error)
            b = b + lr * error
            co_loi = True
    if not co_loi:
        print(f"Hoi tu sau {epoch + 1} vong lap")
        break

print("Ma tran trong so W cuoi cung:\n", W)
print("Vector nguong b cuoi cung:", b)

kq = np.where((np.dot(x_moi, W) + b) >= 0, 1, 0)
print("Du doan cho", x_moi, "la:", kq)