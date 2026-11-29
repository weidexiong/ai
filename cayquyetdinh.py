import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text

# ================= THAY ĐỀ BÀI Ở ĐÂY =================
data = {
    'ThoiTiet': ['Nang', 'Nang', 'Mua', 'Mua', 'Nang'],
    'Gio':      ['Manh', 'Nhe',  'Manh', 'Nhe', 'Nhe'],
    'DiChoi':   ['Khong', 'Co',  'Khong', 'Co', 'Co']
}
cac_cot_dau_vao = ['ThoiTiet', 'Gio']
cot_ket_qua = 'DiChoi'
mau_moi = {'ThoiTiet': 'Mua', 'Gio': 'Nhe'}
tieu_chi = 'entropy'  # 'entropy' cho ID3, 'gini' cho CART
# =====================================================

df = pd.DataFrame(data)
X = pd.get_dummies(df[cac_cot_dau_vao])
y = df[cot_ket_qua]

clf = DecisionTreeClassifier(criterion=tieu_chi)
clf.fit(X, y)

print("--- CAU TRUC CAY QUYET DINH ---")
print(export_text(clf, feature_names=list(X.columns)))

df_moi = pd.get_dummies(pd.DataFrame([mau_moi])).reindex(columns=X.columns, fill_value=0)
print("Du doan mau moi:", clf.predict(df_moi))