
from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required
from services.cloudinary_service import upload_to_cloudinary

from models import (
    Certificate, ContactMessage, Experience, GalleryItem,
    Profile, Project, Skill, db, get_default_profile,
)

admin_bp = Blueprint("admin", __name__)


def _text(name, default=""):
    return (request.form.get(name, default) or "").strip()


def _order(default=1):
    try:
        return max(0, int(request.form.get("sort_order", default) or default))
    except (TypeError, ValueError):
        return default



def _upload_image(field_name, folder, current_url="", current_public_id=None):
    file = request.files.get(field_name)
    if not file or not file.filename:
        return current_url, current_public_id, None
    result = upload_to_cloudinary(file, folder=folder)
    if result.get("error"):
        return current_url, current_public_id, result["error"]
    if not result.get("secure_url") or not result.get("public_id"):
        return current_url, current_public_id, "Cloudinary tidak mengembalikan URL/public ID yang valid."
    return result["secure_url"], result["public_id"], None


def _save_or_rollback(message):
    try:
        db.session.commit()
        flash(message, "success")
    except Exception:
        db.session.rollback()
        flash("Perubahan gagal disimpan. Periksa data dan koneksi database.", "error")


@admin_bp.route("/")
@login_required
def dashboard():
    messages = ContactMessage.query.order_by(ContactMessage.created_at.desc()).limit(6).all()
    counts = {
        "projects": Project.query.count(), "skills": Skill.query.count(),
        "experiences": Experience.query.count(), "certificates": Certificate.query.count(),
        "gallery": GalleryItem.query.count(),
        "unread": ContactMessage.query.filter_by(is_read=False).count(),
    }
    return render_template("admin/dashboard.html", profile=Profile.query.first(), counts=counts, messages=messages)


@admin_bp.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    item = Profile.query.first()
    if item is None:
        item = get_default_profile(); db.session.add(item); db.session.commit()
    if request.method == "POST":
        for field in ("name", "title", "email", "phone", "location", "bio", "github", "linkedin", "instagram", "cv_url"):
            setattr(item, field, _text(field, getattr(item, field) or ""))
        for field, folder in (("profile_image", "portfolio/profile"), ("hero_image", "portfolio/hero")):
            url, public_id, error = _upload_image(field + "_file", folder, getattr(item, field), getattr(item, field + "_public_id"))
            if error:
                flash(error, "error")
                return redirect(url_for("admin.profile"))
            setattr(item, field, url)
            setattr(item, field + "_public_id", public_id)
            # URL lama masih bisa diedit manual tanpa mengunggah ulang.
            manual_url = _text(field)
            if manual_url and not request.files.get(field + "_file"):
                setattr(item, field, manual_url)
        _save_or_rollback("Profil berhasil diperbarui.")
        return redirect(url_for("admin.profile"))
    return render_template("admin/profile.html", profile=item)


@admin_bp.route("/skills", methods=["GET", "POST"])
@login_required
def skills():
    if request.method == "POST":
        name = _text("name")
        if not name:
            flash("Nama skill wajib diisi.", "error")
        else:
            db.session.add(Skill(name=name, category=_text("category", "Core"), level=_text("level", "Intermediate"), icon=_text("icon", "sparkle"), sort_order=_order(Skill.query.count()+1)))
            _save_or_rollback("Skill berhasil ditambahkan.")
        return redirect(url_for("admin.skills"))
    return render_template("admin/skills.html", skills=Skill.query.order_by(Skill.sort_order, Skill.id).all())


@admin_bp.route("/skills/<int:item_id>/update", methods=["POST"])
@login_required
def update_skill(item_id):
    item=Skill.query.get_or_404(item_id)
    item.name=_text("name",item.name); item.category=_text("category",item.category); item.level=_text("level",item.level); item.icon=_text("icon",item.icon); item.sort_order=_order(item.sort_order)
    _save_or_rollback("Skill berhasil diperbarui."); return redirect(url_for("admin.skills"))


@admin_bp.route("/skills/<int:item_id>/delete", methods=["POST"])
@login_required
def delete_skill(item_id):
    db.session.delete(Skill.query.get_or_404(item_id)); _save_or_rollback("Skill berhasil dihapus."); return redirect(url_for("admin.skills"))


@admin_bp.route("/projects", methods=["GET", "POST"])
@login_required
def projects():
    if request.method == "POST":
        title=_text("title")
        if not title: flash("Judul project wajib diisi.","error")
        else:
            image_url, public_id, error = _upload_image("image_file", "portfolio/projects", _text("image"), None)
            if error:
                flash(error, "error")
            else:
                db.session.add(Project(title=title, category=_text("category","Web Application"), summary=_text("summary") or title, description=_text("description"), stack=_text("stack"), image=image_url, image_public_id=public_id, link=_text("link","#"), featured=request.form.get("featured")=="on"))
                _save_or_rollback("Project berhasil ditambahkan.")
        return redirect(url_for("admin.projects"))
    return render_template("admin/projects.html", projects=Project.query.order_by(Project.featured.desc(),Project.created_at.desc()).all())


@admin_bp.route("/projects/<int:item_id>/update", methods=["POST"])
@login_required
def update_project(item_id):
    item=Project.query.get_or_404(item_id)
    for field in ("title","category","summary","description","stack","link"): setattr(item,field,_text(field,getattr(item,field) or ""))
    uploaded_url, public_id, error = _upload_image("image_file", "portfolio/projects", item.image, item.image_public_id)
    if error:
        flash(error, "error")
        return redirect(url_for("admin.projects"))
    item.image = _text("image", uploaded_url) if _text("image") and not request.files.get("image_file") else uploaded_url
    item.image_public_id = public_id
    item.featured=request.form.get("featured")=="on"
    _save_or_rollback("Project berhasil diperbarui."); return redirect(url_for("admin.projects"))


@admin_bp.route("/projects/<int:item_id>/delete", methods=["POST"])
@login_required
def delete_project(item_id):
    db.session.delete(Project.query.get_or_404(item_id)); _save_or_rollback("Project berhasil dihapus."); return redirect(url_for("admin.projects"))


@admin_bp.route("/experiences", methods=["GET", "POST"])
@login_required
def experiences():
    if request.method == "POST":
        role,company=_text("role"),_text("company")
        if not role or not company: flash("Posisi dan institusi wajib diisi.","error")
        else:
            image_url, public_id, error = _upload_image("image_file", "portfolio/experience")
            if error:
                flash(error, "error")
            else:
                db.session.add(Experience(role=role,company=company,period=_text("period"),description=_text("description"),image_url=image_url,image_public_id=public_id))
                _save_or_rollback("Pengalaman berhasil ditambahkan.")
        return redirect(url_for("admin.experiences"))
    return render_template("admin/experiences.html", experiences=Experience.query.order_by(Experience.created_at.desc()).all(), items=GalleryItem.query.order_by(GalleryItem.sort_order, GalleryItem.id).all())


@admin_bp.route("/experiences/<int:item_id>/update", methods=["POST"])
@login_required
def update_experience(item_id):
    item=Experience.query.get_or_404(item_id)
    for f in ("role","company","period","description"): setattr(item,f,_text(f,getattr(item,f) or ""))
    image_url, public_id, error = _upload_image("image_file", "portfolio/experience", item.image_url or "", item.image_public_id)
    if error:
        flash(error, "error")
        return redirect(url_for("admin.experiences"))
    item.image_url, item.image_public_id = image_url, public_id
    _save_or_rollback("Pengalaman berhasil diperbarui."); return redirect(url_for("admin.experiences"))


@admin_bp.route("/experiences/<int:item_id>/delete", methods=["POST"])
@login_required
def delete_experience(item_id):
    db.session.delete(Experience.query.get_or_404(item_id)); _save_or_rollback("Pengalaman berhasil dihapus."); return redirect(url_for("admin.experiences"))


@admin_bp.route("/experiences/gallery", methods=["POST"])
@login_required
def add_gallery_item():
    title = _text("gallery_title")
    image_url = _text("gallery_image_url")
    image_url, public_id, upload_error = _upload_image("gallery_image_file", "portfolio/campus-memories", image_url, None)
    if upload_error:
        flash(upload_error, "error")
    elif not title or not image_url:
        flash("Judul dan file gambar/URL foto dokumentasi wajib diisi.", "error")
    else:
        try:
            item = GalleryItem(
                title=title,
                caption=_text("gallery_caption"),
                image_url=image_url,
                image_public_id=public_id,
                alt_text=_text("gallery_alt_text") or title,
                sort_order=_order(GalleryItem.query.count() + 1),
                target_x=float(request.form.get("target_x", 0) or 0),
                target_y=float(request.form.get("target_y", 0) or 0),
                target_rot=float(request.form.get("target_rot", 0) or 0),
            )
            db.session.add(item)
            _save_or_rollback("Dokumentasi berhasil ditambahkan.")
        except (TypeError, ValueError):
            db.session.rollback()
            flash("Nilai posisi dan rotasi harus berupa angka.", "error")
    return redirect(url_for("admin.experiences") + "#campus-memories")


@admin_bp.route("/experiences/gallery/<int:item_id>/update", methods=["POST"])
@login_required
def update_gallery_item(item_id):
    item = GalleryItem.query.get_or_404(item_id)
    title = _text("gallery_title", item.title)
    image_url = _text("gallery_image_url", item.image_url)
    image_url, public_id, upload_error = _upload_image("gallery_image_file", "portfolio/campus-memories", image_url, item.image_public_id)
    if upload_error:
        flash(upload_error, "error")
    elif not title or not image_url:
        flash("Judul dan file gambar/URL foto dokumentasi wajib diisi.", "error")
    else:
        try:
            item.title = title
            item.caption = _text("gallery_caption", item.caption or "")
            item.image_url = image_url
            item.image_public_id = public_id
            item.alt_text = _text("gallery_alt_text", item.alt_text or title) or title
            item.sort_order = _order(item.sort_order)
            item.target_x = float(request.form.get("target_x", item.target_x) or 0)
            item.target_y = float(request.form.get("target_y", item.target_y) or 0)
            item.target_rot = float(request.form.get("target_rot", item.target_rot) or 0)
            _save_or_rollback("Dokumentasi berhasil diperbarui.")
        except (TypeError, ValueError):
            db.session.rollback()
            flash("Nilai posisi dan rotasi harus berupa angka.", "error")
    return redirect(url_for("admin.experiences") + "#campus-memories")


@admin_bp.route("/experiences/gallery/<int:item_id>/delete", methods=["POST"])
@login_required
def delete_gallery_item(item_id):
    db.session.delete(GalleryItem.query.get_or_404(item_id))
    _save_or_rollback("Dokumentasi berhasil dihapus.")
    return redirect(url_for("admin.experiences") + "#campus-memories")


@admin_bp.route("/contacts")
@login_required
def contacts():
    messages=ContactMessage.query.order_by(ContactMessage.created_at.desc()).all()
    return render_template("admin/contacts.html", messages=messages)


@admin_bp.route("/contacts/<int:message_id>/read", methods=["POST"])
@login_required
def mark_message_read(message_id):
    item=ContactMessage.query.get_or_404(message_id); item.is_read=True; _save_or_rollback("Pesan ditandai telah dibaca."); return redirect(url_for("admin.contacts"))


@admin_bp.route("/contacts/<int:message_id>/delete", methods=["POST"])
@login_required
def delete_message(message_id):
    db.session.delete(ContactMessage.query.get_or_404(message_id)); _save_or_rollback("Pesan berhasil dihapus."); return redirect(url_for("admin.contacts"))
