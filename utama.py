import streamlit as st
import pandas as pd
import os

# Konfigurasi Halaman
st.set_page_config(page_title="iBox Catalog", layout="wide")

# 1. Banner / Logo (opsional)
if os.path.exists("ibox_banner.png"):
    st.image("ibox_banner.png", use_container_width=True)

st.title("📱 Katalog Produk iBox")
st.divider()

try:
    if os.path.exists("data_ibox1.csv"):
        df = pd.read_csv("data_ibox1.csv")
        df = df.dropna(subset=['foto'])
        
        daftar_kategori = df['kategori'].unique()
        
        for kat in daftar_kategori:
            st.header(f"🔹 Produk {kat.capitalize()}")
            data_per_kat = df[df['kategori'] == kat]
            
            cols = st.columns(4)
            
            for index, row in data_per_kat.reset_index().iterrows():
                nama_foto = str(row['foto']).strip()
                
                with cols[index % 4]:
                    if os.path.exists(nama_foto):
                        st.image(nama_foto, use_container_width=True)
                        st.subheader(row['nama'])
                        
                        # Harga & Status
                        st.markdown(f"### **Rp {row['harga']:,}**") 
                        st.markdown(f"**Status:** {row['status']}")
                        st.markdown(f"**Stok:** {row['stok']} unit")
                    else:
                        st.warning(f"Foto {nama_foto} tidak ditemukan")
            st.divider()
            
    else:
        st.error("File 'data_ibox1.csv' tidak ditemukan!")

except Exception as e:
    st.error(f"Terjadi kesalahan: {e}")

# --- BAGIAN KONTAK & ALAMAT (FOOTER) ---
st.write("")
st.divider()
st.subheader("📍 Hubungi iBox")
col_info1, col_info2 = st.columns(2)

with col_info1:
    st.markdown("""
    **Alamat Toko iBox:**  
    Jl. Malioboro No. 45,  
    Kota Yogyakarta.
    """)

with col_info2:
    no_hp = "62895422455728"  # ganti dengan nomor iBox Jogja
    pesan_wa = "Halo, saya tertarik membeli produk iBox."
    link_wa = f"https://wa.me/{no_hp}?text={pesan_wa.replace(' ', '%20')}"
    
    st.markdown("**WhatsApp:**")
    st.link_button("📱 Pesan Sekarang via WhatsApp", link_wa)

st.caption("© 2026 iBox Digital Store - Semua Hak Dilindungi")
