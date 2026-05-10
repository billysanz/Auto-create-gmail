markdown
# 📧 Auto Gmail Creator

Script Python otomatis untuk membuat akun Gmail menggunakan Selenium WebDriver.  
**Tujuan Edukasi** – Memahami cara kerja otomatisasi web dan pengujian form.

> ⚠️ **Peringatan**: Penggunaan script ini untuk membuat akun massal atau melanggar Ketentuan Layanan Google dapat mengakibatkan pemblokiran IP, akun, atau tindakan hukum. Gunakan secara bertanggung jawab.

---

## 📋 Fitur

- Mengisi formulir pendaftaran Gmail secara otomatis
- Mendukung input dari file CSV (nama depan, nama belakang, password)
- Anti-deteksi dasar (user-agent, disable automation flags)
- Fallback selector untuk tombol "Next" dan "Skip"
- Mode headless (tanpa GUI) untuk server/VPS
- Delay acak untuk menghindari deteksi bot

---

## 🛠️ Prasyarat

- **Python 3.8+** terinstal
- **Google Chrome** versi terbaru
- Koneksi internet stabil

---

## 📦 Instalasi

1. **Clone atau download** script ini ke folder proyek.

2. **Install dependensi** menggunakan pip:

```bash
pip install pandas selenium webdriver-manager
Atau jika menggunakan pip3:

bash
pip3 install pandas selenium webdriver-manager
Pastikan ChromeDriver akan diunduh otomatis oleh webdriver-manager saat pertama kali dijalankan.

📁 Struktur Folder
text
AUTO_GMAIL/
├── auto_gmail.py          # Script utama
├── akun.csv               # File data akun (contoh)
└── README.md              # File ini
📄 Format File akun.csv
Buat file akun.csv di folder yang sama dengan script. Formatnya:

csv
first_name,last_name,password
Andi,Saputra,Password123!
Budi,Santoso,SecurePass456!
Citra,Kirana,MyP@ssw0rd
Catatan: Jangan gunakan spasi setelah koma. Simpan dengan encoding UTF-8.

🚀 Cara Menjalankan
Mode Normal (dengan tampilan browser)
bash
python auto_gmail.py
Mode Headless (tanpa GUI, untuk server)
Edit file auto_gmail.py, ubah baris:

python
USE_HEADLESS = False   # menjadi True
Kemudian jalankan:

bash
python auto_gmail.py
Jika di server tanpa display, install xvfb atau gunakan xvfb-run python auto_gmail.py.

⚙️ Konfigurasi Lanjutan (di dalam script)
Variabel	Fungsi	Default
USE_HEADLESS	Jalankan tanpa tampilan browser	False
WAIT_TIME	Timeout maksimum menunggu elemen (detik)	20
USER_DATA_DIR	Path profile Chrome untuk menyimpan session	None
Anda juga dapat menyesuaikan user-agent dan opsi anti-deteksi di fungsi setup_driver().

❗ Kendala Umum
1. ModuleNotFoundError: No module named 'pandas'
Solusi: Install modul yang kurang:

bash
pip install pandas selenium webdriver-manager
2. SessionNotCreatedException (ChromeDriver versi tidak cocok)
Solusi: Update Chrome driver otomatis dengan:

bash
pip install --upgrade webdriver-manager
Atau install ulang Chrome.

3. no such element: Unable to locate element
Penyebab: Google mengubah struktur halaman atau koneksi lambat.
Solusi: Perbarui selector di fungsi click_next(), atau perpanjang WAIT_TIME.

4. Akun tidak berhasil dibuat karena verifikasi nomor telepon
Catatan: Google terkadang mewajibkan verifikasi SMS. Script akan mencoba menekan tombol "Skip", tetapi jika tidak ada, pembuatan akun akan terhenti. Untuk bypass, diperlukan integrasi API SMS berbayar (di luar cakupan).

📜 Lisensi
Script ini dirilis untuk tujuan pembelajaran dan riset keamanan web.
Penulis tidak bertanggung jawab atas penyalahgunaan.

🙏 Kontribusi
Silakan buat issue atau pull request jika menemukan bug atau ingin menambahkan fitur.

📧 Kontak
Dibuat oleh: xtreme1337 TEAM – untuk keperluan edukasi.

Selamat mencoba, dan gunakan dengan bijak! 🚀
