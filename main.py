import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Aplikasi Multi-Fungsi", page_icon="✨", layout="centered")

# Styling tambahan
st.markdown(
    """
    <style>
    .main {
        background-color: #f9f9f9;
    }
    h1 {
        color: #2E8B57;
        text-align: center;
    }
    .stSidebar {
        background-color: #e3f2fd;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Judul Aplikasi
st.title("✨ Aplikasi Serbaguna dengan Streamlit")
st.write("Aplikasi dengan 3 fitur: **🧮 Kalkulator**, **🌡️ Konversi Suhu**, dan **🔢 Deret Fibonacci**")

menu = st.sidebar.radio("📌 Pilih Fitur", ["Kalkulator", "Konversi Suhu", "Deret Fibonacci"])

if menu == "Kalkulator":
    st.header("🧮 Kalkulator Sederhana")

    col1, col2 = st.columns(2)
    with col1:
        a = st.number_input("Masukkan Angka Pertama", value=0.0)
    with col2:
        b = st.number_input("Masukkan Angka Kedua", value=0.0)

    operator = st.selectbox("Pilih Operator", ["+", "-", "×", "÷"])

    if st.button("Hitung"):
        if operator == "+":
            hasil = a + b
        elif operator == "-":
            hasil = a - b
        elif operator == "×":
            hasil = a * b
        elif operator == "÷":
            hasil = "Error: Tidak bisa dibagi 0" if b == 0 else a / b
        st.success(f"Hasil: **{hasil}**")


elif menu == "Konversi Suhu":
    st.header("🌡️ Konversi Suhu")

    pilihan = st.selectbox("Satuan Awal", ["Celcius", "Reamur", "Fahrenheit"])
    nilai = st.number_input("Masukkan Nilai Suhu", value=0.0)

    if pilihan == "Celcius":
        reamur = (4/5) * nilai
        fahrenheit = (9/5) * nilai + 32
        st.info(f"**{nilai} °C = {reamur} °R**")
        st.success(f"**{nilai} °C = {fahrenheit} °F**")

    elif pilihan == "Reamur":
        celcius = (5/4) * nilai
        fahrenheit = (9/4) * nilai + 32
        st.info(f"**{nilai} °R = {celcius} °C**")
        st.success(f"**{nilai} °R = {fahrenheit} °F**")

    elif pilihan == "Fahrenheit":
        celcius = (5/9) * (nilai - 32)
        reamur = (4/9) * (nilai - 32)
        st.info(f"**{nilai} °F = {celcius} °C**")
        st.success(f"**{nilai} °F = {reamur} °R**")


elif menu == "Deret Fibonacci":
    st.header("🔢 Deret Fibonacci")

    n = st.number_input("Masukkan jumlah suku", min_value=1, step=1)

    def fibonacci(n):
        deret = []
        a, b = 0, 1
        for _ in range(n):
            deret.append(a)
            a, b = b, a + b
        return deret

    if st.button("Tampilkan Deret"):
        hasil = fibonacci(int(n))
        st.success(f"Deret Fibonacci {n} suku: {hasil}")

        # Visualisasi grafik
        fig, ax = plt.subplots()
        ax.plot(range(len(hasil)), hasil, marker="o", linestyle="--", color="green")
        ax.set_title("Visualisasi Deret Fibonacci")
        ax.set_xlabel("Index")
        ax.set_ylabel("Nilai")
        st.pyplot(fig)
