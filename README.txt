ANGELA PORTFOLIO — EXPERIENCE + CAMPUS MEMORIES OVERLAY

Isi overlay:
- models.py: menambahkan tabel GalleryItem dan seed awal 9 dokumentasi berdasarkan kartu pada index.html yang kamu kirim. Seed hanya berjalan saat tabel gallery_items masih kosong.
- routes/admin.py: CRUD dokumentasi berada di halaman Experience; sidebar tetap enam menu.
- routes/portfolio.py: mengirim gallery_items ke index.html.
- templates/index.html: hanya isi kartu di #polaroid-arena yang diubah menjadi loop Jinja; wrapper, judul, tombol, dan kelas kartu dipertahankan.
- templates/admin/experiences.html: timeline pengalaman + pengelolaan Polaroid.
- static/js/main.js: handler tombol Spread/Grid/Stack ditambahkan; reveal dan modal yang ada dipertahankan.

PENTING SEBELUM MENERAPKAN
1. Backup folder project dan database terlebih dahulu.
2. Pastikan models.py kamu masih sesuai dengan versi yang kamu kirim (model User, Profile, Skill, Project, Experience, Certificate, ContactMessage, PortfolioSetting). File models.py dalam overlay berasal dari struktur model tersebut dan menambahkan GalleryItem.
3. Salin file overlay ke lokasi relatif yang sama di project, timpa file yang disebutkan. Jangan timpa .env, database, static/uploads, .git, atau .venv.
4. Tidak perlu ALTER TABLE untuk kolom lama: overlay tidak menambahkan kolom ke tabel Experience/Certificate. Tabel gallery_items baru dibuat oleh db.create_all() saat aplikasi start.
5. Saat aplikasi pertama kali start setelah overlay, seed_data() akan mengisi 9 item awal hanya bila gallery_items kosong. Jika tabel sudah berisi data, tidak akan ditimpa.
6. Jalankan aplikasi lokal dan periksa /admin/experiences. Setelah memastikan semua foto tampil benar, baru deploy.

CATATAN SUMBER GAMBAR
Sembilan item awal memakai src yang persis ditemukan di index.html yang kamu kirim: /static/images/organization-01.jpeg sampai organization-09.jpg. Jika pada project aktif gambar-gambar itu sudah diganti menjadi URL Cloudinary, ubah URL melalui admin setelah login. Jangan hapus aset Cloudinary yang sudah ada.

VALIDASI YANG DILAKUKAN PADA PAKET
- Syntax Python diperiksa dengan ast.parse.
- Struktur Jinja diperiksa secara tekstual; runtime Flask/DB dan tampilan browser belum dapat dijalankan di lingkungan project lokalmu.
