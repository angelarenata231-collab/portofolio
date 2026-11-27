import os
from pathlib import Path
from io import BytesIO

from PIL import Image

from dotenv import load_dotenv

load_dotenv()

try:
    import cloudinary
    import cloudinary.uploader
except Exception:  # pragma: no cover
    cloudinary = None

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
MAX_IMAGE_BYTES = 5 * 1024 * 1024


def upload_to_cloudinary(file_storage, folder="portfolio"):
    """Upload one validated image and return its secure URL + public ID."""
    if file_storage is None or not getattr(file_storage, "filename", ""):
        return {"error": "Pilih file gambar terlebih dahulu."}

    extension = Path(file_storage.filename).suffix.lower()
    if extension not in ALLOWED_EXTENSIONS:
        return {"error": "Format gambar harus JPG, JPEG, PNG, atau WebP."}

    data = file_storage.read(MAX_IMAGE_BYTES + 1)
    file_storage.seek(0)
    if not data:
        return {"error": "File gambar kosong."}
    if len(data) > MAX_IMAGE_BYTES:
        return {"error": "Ukuran gambar maksimal 5 MB."}
    try:
        image = Image.open(BytesIO(data))
        image.verify()
        if image.format not in {"JPEG", "PNG", "WEBP"}:
            return {"error": "Isi file bukan gambar JPG, PNG, atau WebP yang valid."}
    except Exception:
        return {"error": "File gambar rusak atau formatnya tidak valid."}

    if cloudinary is None:
        return {"error": "Library Cloudinary belum tersedia. Jalankan pip install -r requirements.txt."}

    cloud_name = os.getenv("CLOUDINARY_CLOUD_NAME")
    api_key = os.getenv("CLOUDINARY_API_KEY")
    api_secret = os.getenv("CLOUDINARY_API_SECRET")
    if not all((cloud_name, api_key, api_secret)):
        return {"error": "Konfigurasi Cloudinary belum lengkap di environment lokal/Vercel."}

    cloudinary.config(cloud_name=cloud_name, api_key=api_key, api_secret=api_secret, secure=True)
    try:
        result = cloudinary.uploader.upload(
            file_storage,
            folder=folder,
            resource_type="image",
            use_filename=True,
            unique_filename=True,
            overwrite=False,
        )
        return {"secure_url": result.get("secure_url"), "public_id": result.get("public_id")}
    except Exception:
        return {"error": "Upload Cloudinary gagal. Periksa koneksi dan konfigurasi Cloudinary."}
