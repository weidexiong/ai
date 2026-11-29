import numpy as np

# ================= THAY ĐỀ BÀI Ở ĐÂY =================
X = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])
y = np.array([0, 0, 0, 1])

w = np.array([0.0, 0.0])  # Số phần tử bằng số cột của X
b = 0.0
lr = 0.1
epochs = 20

x_moi = np.array([1, 1])
# =====================================================

for epoch in range(epochs):
    co_loi = False
    for xi, yi in zip(X, y):
        y_pred = 1 if (np.dot(xi, w) + b) >= 0 else 0
        error = yi - y_pred
        if error != 0:
            w = w + lr * error * xi
            b = b + lr * error
            co_loi = True
    if not co_loi:
        print(f"Hoi tu sau {epoch + 1} vong lap")
        break

print("Trong so W cuoi cung:", w)
print("Nguong b cuoi cung:", b)

kq = 1 if (np.dot(x_moi, w) + b) >= 0 else 0
print("Du doan cho", x_moi, "la:", kq)