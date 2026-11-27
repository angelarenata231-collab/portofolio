
import os
import hashlib
import json
from pathlib import Path

import cloudinary
import cloudinary.uploader
from dotenv import load_dotenv

load_dotenv()

cloudinary.config(
    cloud_name=os.getenv("CLOUDINARY_CLOUD_NAME"),
    api_key=os.getenv("CLOUDINARY_API_KEY"),
    api_secret=os.getenv("CLOUDINARY_API_SECRET"),
)

if not all([
    os.getenv("CLOUDINARY_CLOUD_NAME"),
    os.getenv("CLOUDINARY_API_KEY"),
    os.getenv("CLOUDINARY_API_SECRET"),
]):
    raise RuntimeError("Cloudinary credentials belum lengkap.")

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "static" / "images"

FOLDERS = {
    "profile-portrait.png": "portfolio/profile",
    "experience-01.jpg": "portfolio/experience",
    "experience-02.jpg": "portfolio/experience",
    "organization-01.jpeg": "portfolio/organization",
    "organization-02.jpeg": "portfolio/organization",
    "organization-03.jpeg": "portfolio/organization",
    "organization-04.jpeg": "portfolio/organization",
    "organization-04.jpg": "portfolio/organization",
    "awards.jpg": "portfolio/awards",
}

uploaded_hashes = {}
image_urls = {}

for filename, folder in FOLDERS.items():
    path = IMAGE_DIR / filename

    if not path.is_file():
        raise FileNotFoundError(f"Gambar tidak ditemukan: {path}")

    file_hash = hashlib.sha256(path.read_bytes()).hexdigest()

    if file_hash in uploaded_hashes:
        image_urls[filename] = uploaded_hashes[file_hash]
        print(f"DUPLIKAT : {filename}")
        continue

    result = cloudinary.uploader.upload(
        str(path),
        folder=folder,
        public_id=path.stem,
        overwrite=True,
        resource_type="image",
    )

    url = result["secure_url"]
    uploaded_hashes[file_hash] = url
    image_urls[filename] = url

    print(f"BERHASIL : {filename}")

output = BASE_DIR / "cloudinary_image_urls.json"
output.write_text(
    json.dumps(image_urls, indent=4),
    encoding="utf-8",
)

print(f"\nSelesai. URL gambar tersimpan di: {output}")
print(f"Jumlah gambar unik: {len(uploaded_hashes)}")
print(f"Jumlah file terpetakan: {len(image_urls)}")
