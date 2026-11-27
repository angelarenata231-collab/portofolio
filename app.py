import os

from flask import Flask
from flask_login import LoginManager
from sqlalchemy import inspect, text

from config import config
from models import db

login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message_category = "info"


@login_manager.user_loader
def load_user(user_id):
    from models import User

    return User.query.get(int(user_id))


def migrate_admin_schema():
    additions = {
        "profiles": {
            "profile_image_public_id": "VARCHAR(255)",
            "hero_image_public_id": "VARCHAR(255)",
        },
        "projects": {
            "image_public_id": "VARCHAR(255)",
        },
        "experiences": {
            "image_url": "VARCHAR(500)",
            "image_public_id": "VARCHAR(255)",
        },
        "gallery_items": {
            "image_public_id": "VARCHAR(255)",
        },
        "certificates": {
            "image_url": "VARCHAR(255)",
            "document_url": "VARCHAR(255)",
        },
    }

    with db.engine.begin() as connection:
        inspector = inspect(connection)
        existing_tables = set(inspector.get_table_names())
        preparer = connection.dialect.identifier_preparer

        for table, columns in additions.items():
            if table not in existing_tables:
                continue

            existing_columns = {
                column["name"]
                for column in inspector.get_columns(table)
            }

            for column, sql_type in columns.items():
                if column not in existing_columns:
                    quoted_table = preparer.quote(table)
                    quoted_column = preparer.quote(column)

                    statement = (
                        f"ALTER TABLE {quoted_table} "
                        f"ADD COLUMN {quoted_column} {sql_type} NULL"
                    )

                    connection.execute(text(statement))
                    existing_columns.add(column)

                    print(f"[MIGRATION] Added {table}.{column}")



def create_app():
    app = Flask(__name__)
    env = os.getenv("FLASK_ENV", "development")
    app.config.from_object(config[env])

    db.init_app(app)
    login_manager.init_app(app)

    # Semua operasi database harus berada di dalam context ini.
    with app.app_context():
        from models import seed_data

        db.create_all()
        migrate_admin_schema()
        seed_data()

    from routes.admin import admin_bp
    from routes.auth import auth_bp
    from routes.contact import contact_bp
    from routes.portfolio import portfolio_bp
    from routes.upload import upload_bp

    app.register_blueprint(portfolio_bp)
    app.register_blueprint(contact_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp, url_prefix="/admin")
    app.register_blueprint(upload_bp, url_prefix="/upload")

    return app

app = create_app()


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False, host="0.0.0.0", port=5000)
