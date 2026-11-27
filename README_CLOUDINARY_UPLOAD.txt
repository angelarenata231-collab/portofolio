CLOUDINARY IMAGE UPLOAD - IMPLEMENTATION NOTES

1. Set these environment variables locally (do not commit .env):
   CLOUDINARY_CLOUD_NAME
   CLOUDINARY_API_KEY
   CLOUDINARY_API_SECRET

2. Set the same three variables in Vercel > Project > Settings > Environment Variables.
   Redeploy after setting them.

3. Install dependencies if needed:
   pip install -r requirements.txt

4. On application startup, app.py performs additive schema migration for the new
   public_id fields and Experience image fields. Existing image URLs are retained.
   Do not drop or recreate any database table.

5. Admin uploads accept JPG/JPEG, PNG, and WebP up to 5 MB. Uploads are sent
   server-side to Cloudinary. The secure_url and public_id are saved in TiDB.

6. Existing Cloudinary images are not re-uploaded or deleted. Replacing an image
   updates the record to the new Cloudinary URL/public_id; old Cloudinary assets
   are intentionally left untouched to avoid deleting assets still in use.

7. This overlay changes only the files included in the ZIP. Extract it into the
   existing project root and allow files to merge/overwrite. Keep your .env,
   database, .git, and .venv untouched.

IMPORTANT:
- Do not send or commit .env or Cloudinary API secrets.
- Rotate credentials if they were included in a shared archive.
- The public project cards in the current index.html are still hard-coded. Project
  image uploads are stored in the database and visible in admin; displaying those
  images in public project cards requires a separate project-section dynamic-data
  conversion that preserves the current six-card design and content.
