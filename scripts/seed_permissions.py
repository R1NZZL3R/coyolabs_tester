"""Llena las tablas permissions y role_permissions. Se puede ejecutar las veces que haga falta.

Uso (desde la raíz del proyecto):  python scripts/seed_permissions.py
Solo agrega lo que falte; no borra ni modifica filas existentes.
"""
import os
import sys

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from app.extensions import db
from app.models.permission import Permission, RolePermission

_TODOS = ("STUDENT", "TEACHER", "STAFF", "ADMIN", "SUPERADMIN")
_ADMINS = ("ADMIN", "SUPERADMIN")

# nombre: (descripción, roles que lo reciben)
PERMISSIONS = {
    "debts.view_own": ("Ver los adeudos propios", _TODOS),
    "debts.view_all": ("Ver todos los adeudos y su detalle", _ADMINS),
    "debts.create": ("Registrar adeudos", _ADMINS),
    "debts.close": ("Registrar pagos y cerrar adeudos", _ADMINS),
}


def seed_permissions():
    """Requiere un contexto de aplicación activo. Devuelve (permisos, asignaciones) agregados."""
    new_permissions = new_links = 0
    for name, (description, roles) in PERMISSIONS.items():
        permission = Permission.query.filter_by(name=name).first()
        if permission is None:
            permission = Permission(name=name, description=description)
            db.session.add(permission)
            db.session.flush()
            new_permissions += 1
        for role in roles:
            if RolePermission.query.filter_by(role=role, permission_id=permission.id).first() is None:
                db.session.add(RolePermission(role=role, permission_id=permission.id))
                new_links += 1
    db.session.commit()
    return new_permissions, new_links


if __name__ == "__main__":
    from app import create_app

    with create_app().app_context():
        created, linked = seed_permissions()
    print(f"Permisos agregados: {created}. Asignaciones agregadas: {linked}.")
