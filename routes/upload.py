from flask import Blueprint, jsonify, request
from flask_login import login_required
from services.cloudinary_service import upload_to_cloudinary

upload_bp = Blueprint("upload", __name__)


@upload_bp.route("/image", methods=["POST"])
@login_required
def upload_image():
    file = request.files.get("file")
    folder = (request.form.get("folder") or "portfolio/misc").strip().strip("/")
    if not folder.startswith("portfolio/"):
        folder = "portfolio/misc"
    result = upload_to_cloudinary(file, folder=folder)
    if result.get("error"):
        return jsonify({"success": False, "message": result["error"]}), 400
    return jsonify({"success": True, "secure_url": result["secure_url"], "public_id": result["public_id"]})
