# Angela Renata Evlyne — Portfolio

Portofolio berbasis Flask dengan tampilan dark modern yang responsif dan interaktif.

## Pembaruan tampilan
- Hero section bergaya editorial dengan identitas dan ajakan eksplorasi.
- Navigasi mengambang dan menu mobile.
- Bagian About, Skills, Experience, dan Organizations.
- Tab interaktif Projects, Certificates, dan Awards.
- Animasi reveal saat scroll, hover cards, dan penanda navigasi aktif.
- Bagian Contact dengan tautan sosial dan QR code.

## Menjalankan secara lokal (Windows / PowerShell)
1. Buka folder project di VS Code.
2. Aktifkan virtual environment yang sudah kamu gunakan. Jika belum ada, buat dengan `py -m venv .venv`.
3. Jalankan `python -m pip install -r requirements.txt`.
4. Salin `.env.example` menjadi `.env`, lalu isi kredensial layanan milikmu. Jangan membagikan file `.env`.
5. Jalankan `python app.py`.
6. Buka `http://127.0.0.1:5000`.

## Konfigurasi layanan
- TiDB: atur `DATABASE_URL` sesuai connection string TiDB Cloud.
- Cloudinary: isi `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, dan `CLOUDINARY_API_SECRET`.
- Resend: isi `RESEND_API_KEY` jika fitur email digunakan.
- Flask: ganti `SECRET_KEY` dengan nilai acak yang kuat untuk deployment.

File `.env`, virtual environment, folder `.git`, dan file backup database tidak disertakan dalam paket ini. Database lokal `portfolio.db` disertakan agar bisa langsung dicoba secara lokal.
