import numpy as np
from sklearn.linear_model import LinearRegression

# ================= THAY ĐỀ BÀI Ở ĐÂY =================
# Nhập cột đầu vào X (mỗi mẫu là 1 cặp ngoặc vuông)
X = np.array([
    [50],
    [60],
    [70],
    [80],
    [90]
])
# Nhập cột kết quả y
y = np.array([1.5, 1.8, 2.1, 2.4, 2.7])

# Nhập giá trị mới cần dự đoán
X_moi = np.array([[100]])
# =====================================================

model = LinearRegression()
model.fit(X, y)

print("He so w (coef):", model.coef_)
print("He so chan b (intercept):", model.intercept_)
print("Du doan gia tri moi:", model.predict(X_moi))