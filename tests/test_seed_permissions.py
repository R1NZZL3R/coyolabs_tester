from flask import Flask

from app.extensions import db
from app.models.permission import Permission, RolePermission
from app.utils.permissions import has_permission
from scripts.seed_permissions import PERMISSIONS, seed_permissions


def test_seed_permissions_is_idempotent_and_respects_roles():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite://"
    db.init_app(app)
    with app.app_context():
        db.metadata.create_all(db.engine, tables=[Permission.__table__, RolePermission.__table__])
        assert seed_permissions() == (len(PERMISSIONS), 11)
        assert seed_permissions() == (0, 0)
        assert has_permission("debts.view_own", "STUDENT")
        assert has_permission("debts.close", "ADMIN")
        assert not has_permission("debts.view_all", "STAFF")
        assert not has_permission("debts.view_own", "PENDING")
