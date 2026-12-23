import streamlit as st
#1. Tạo DataFrame
import pandas as pd

data = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [8, 9, 7, 10, 8, 6, 9, 7, 8, 10],
    "Giua_ky":    [7.5, 8, 6, 9, 7, 5.5, 8.5, 4, 3, 9],
    "Cuoi_ky":    [8, 8, 6.5, 9, 7.5, 6, 9, 4, 4, 9.5],
}
df = pd.DataFrame(data)

#2. Tính điểm tổng kết
df["Tong_ket"] = (0.2 * df["Chuyen_can"]
                  + 0.3 * df["Giua_ky"]
                  + 0.5 * df["Cuoi_ky"]).round(2)

#3. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

#4. Thống kê
diem_tb = df["Tong_ket"].mean()
cao_nhat = df.loc[df["Tong_ket"].idxmax()]
thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_dat = (df["Tong_ket"] >= 5).sum()

#5. Vẽ biểu đồ cột
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Ho_ten"], df["Tong_ket"])
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Sinh viên")
ax.set_ylabel("Điểm")
ax.set_ylim(0, 10)

#6. Web App Streamlit
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

st.subheader("Bảng điểm")
st.dataframe(df, hide_index=True)

st.subheader("Thống kê")
st.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
st.metric("Số sinh viên đạt", f"{so_dat}/{len(df)}")
st.success(f"Cao nhất: {cao_nhat['Ho_ten']} ({cao_nhat['Tong_ket']})")
st.warning(f"Thấp nhất: {thap_nhat['Ho_ten']} ({thap_nhat['Tong_ket']})")

#7. Chọn sinh viên
st.subheader("Tra cứu sinh viên")
ten = st.selectbox("Chọn một sinh viên", df["Ho_ten"])
sv = df[df["Ho_ten"] == ten].iloc[0]
st.write(f"Chuyên cần: {sv['Chuyen_can']}")
st.write(f"Giữa kỳ: {sv['Giua_ky']}")
st.write(f"Cuối kỳ: {sv['Cuoi_ky']}")
st.write(f"Tổng kết: {sv['Tong_ket']}")
st.write(f"Xếp loại: {sv['Xep_loai']}")

#8. Biểu đồ và thông tin người tạo
st.subheader("Biểu đồ")
st.pyplot(fig)
st.caption("Người tạo: Nguyễn Minh Hiền - MSSV: 045204003582")
