import streamlit as st
import pandas as pd

# TITLE
st.title("📝 Aplikasi Absensi Mahasiswa")

# HEADER
st.header("Sistem Absensi Perkuliahan")

# SUBHEADER
st.subheader("Data Kehadiran Mahasiswa")

# TEXT (PARAGRAF)
st.write(
    "Aplikasi ini digunakan untuk mencatat dan menampilkan data kehadiran mahasiswa. "
    "Data absensi membantu dosen dan mahasiswa memantau tingkat kehadiran selama perkuliahan. "
    "Informasi ditampilkan secara sederhana dan mudah dipahami."
)

# CAPTION
st.caption("Data absensi hanya untuk keperluan akademik")

# CODE (POTONGAN CODE)
st.subheader("Contoh Perhitungan Persentase Kehadiran")
st.code("""
hadir = 12
total_pertemuan = 14
persentase = (hadir / total_pertemuan) * 100
print(persentase)
""")

# DATA DISPLAY - TABEL / DATAFRAME
st.subheader("Tabel Absensi Mahasiswa")

data = {
    "Nama Mahasiswa": ["Aldi", "Bima", "Risky", "Ari"],
    "Hadir": [12, 14, 10, 13],
    "Izin": [1, 0, 2, 1],
    "Alpa": [1, 0, 2, 0]
}

df = pd.DataFrame(data)
st.dataframe(df)

# DATA DISPLAY - CHART
st.subheader("Grafik Jumlah Kehadiran")

st.bar_chart(df.set_index("Nama Mahasiswa")["Hadir"])
