"""Prepara una base de datos NUEVA y vacía.

Las migraciones no pueden construir una base desde cero (varias dan por hechas tablas que
ninguna crea), así que aquí se crean las tablas a partir de los modelos, se marca la base como
actualizada (alembic stamp) y se cargan los permisos, las carreras y los niveles. Si la base ya tiene tablas, no hace nada.

Uso (desde la raíz del proyecto):  python scripts/init_db.py
"""
import os
import sys

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import sqlalchemy as sa
from flask_migrate import stamp

from app import create_app
from app.controllers.profile_controller import ALLOWED_CAREER_LEVEL_CODES
from app.extensions import db
from app.models.academic_level import AcademicLevel
from app.models.career import Career
from scripts.seed_permissions import seed_permissions


LEVEL_NAMES = {"TSU": "Técnico Superior Universitario", "ING": "Ingeniería", "LIC": "Licenciatura"}


def seed_catalogs():
    """Carreras y niveles que el perfil espera (los nombres de carrera salen del código)."""
    db.session.add_all([Career(name=name) for name in ALLOWED_CAREER_LEVEL_CODES])
    db.session.add_all([AcademicLevel(code=code, name=name) for code, name in LEVEL_NAMES.items()])
    db.session.commit()


def init_db(app):
    with app.app_context():
        tables = sa.inspect(db.engine).get_table_names()
        if tables:
            raise SystemExit(
                "La base de datos ya tiene tablas; no se modificó nada. "
                "Para actualizarla usa: flask --app run db upgrade"
            )
        db.create_all()
        stamp(directory=os.path.join(BASE_DIR, "migrations"), revision="head")
        seed_permissions()
        seed_catalogs()


if __name__ == "__main__":
    init_db(create_app())
    print("Base de datos creada, marcada como actualizada con permisos, carreras y niveles.")
