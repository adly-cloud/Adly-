import secrets
import string
import math
import streamlit as st


st.set_page_config(
    page_title="Generator Kata Sandi",
    page_icon="🔐",
)

st.title("🔐 Generator Kata Sandi Acak")
st.write("Buat kata sandi acak berdasarkan tingkat keamanan.")

tingkat = st.selectbox(
    "Pilih Tingkat Keamanan",
    ["Rendah", "Sedang", "Tinggi"]
)

panjang = st.slider(
    "Panjang Kata Sandi",
    min_value=6,
    max_value=32,
    value=12
)

hindari_ambigu = st.checkbox(
    "Hindari karakter yang mudah tertukar",
    value=True
)

if tingkat == "Rendah":
    karakter = string.ascii_letters + string.digits

elif tingkat == "Sedang":
    karakter = (
        string.ascii_letters
        + string.digits
        + "!@#$%"
    )

else:
    karakter = (
        string.ascii_letters
        + string.digits
        + string.punctuation
    )

if hindari_ambigu:
    for karakter_ambigu in "Il1O0|`'\"":
        karakter = karakter.replace(karakter_ambigu, "")

if st.button("Buat Kata Sandi", type="primary"):
    kata_sandi = "".join(
        secrets.choice(karakter)
        for _ in range(panjang)
    )

    st.subheader("Kata Sandi Anda:")
    st.code(kata_sandi)

    entropi = panjang * math.log2(len(karakter))

    st.metric(
        label="Estimasi Entropi",
        value=f"{entropi:.1f} bit"
    )

    if entropi < 40:
        st.warning("Tingkat keamanan: Rendah")

    elif entropi < 80:
        st.success("Tingkat keamanan: Sedang")

    else:
        st.success("Tingkat keamanan: Tinggi")