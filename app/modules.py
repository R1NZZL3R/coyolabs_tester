"""Interruptor central de módulos de CoyoLabs.

Los módulos "núcleo" (acceso, perfil, notificaciones, usuarios/roles, inicio,
panel y reservaciones) siempre están activos. Los módulos opcionales están
APAGADOS por defecto: su código y sus datos se conservan, pero desaparecen de
menús, dashboards, rutas (404) y API.

Para reactivarlos define la variable de entorno ENABLED_MODULES, por ejemplo:

    ENABLED_MODULES=inventory,debts,reports
    ENABLED_MODULES=all        # reactiva todos

Módulos opcionales disponibles: ver OPTIONAL_MODULES.
"""
from __future__ import annotations

import os

from flask import abort, request

# Módulo -> prefijos de URL que le pertenecen.
OPTIONAL_MODULES: dict[str, tuple[str, ...]] = {
    "inventory": ("/inventory",),
    "inventory_requests": ("/inventory-requests",),
    "debts": ("/debts",),
    "lostfound": ("/lostfound",),
    "software": ("/software",),
    "print3d": ("/prints3d",),
    "reports": ("/reports",),
    "ra_client": ("/ra_client",),
    "forum": ("/forum",),
    "admin_extra_requests": ("/admin/extra-requests",),
    "api": ("/api",),
    "search": ("/dashboard/search",),
}

# Endpoints sueltos que pertenecen a un módulo opcional aunque vivan en otro
# blueprint (la gestión de materiales/tickets dentro de reservaciones).
ENDPOINT_MODULE: dict[str, str] = {
    "dashboard.dashboard_quick_search": "search",
    **{
        f"reservations.{name}": "inventory_requests"
        for name in (
            "my_active_ticket",
            "my_ticket_request_close",
            "admin_ticket_closure_requests",
            "admin_open_ticket",
            "admin_ticket_detail",
            "admin_ticket_item_update",
            "admin_ticket_item_mark_ready",
            "admin_ticket_close",
            "admin_ticket_update_all",
        )
    },
}


def parse_enabled_modules(raw: str | None) -> frozenset[str]:
    names = {p.strip().lower() for p in (raw or "").split(",") if p.strip()}
    if "all" in names or "*" in names:
        return frozenset(OPTIONAL_MODULES)
    return frozenset(n for n in names if n in OPTIONAL_MODULES)


def enabled_modules() -> frozenset[str]:
    from flask import current_app

    cfg = current_app.config.get("ENABLED_MODULES")
    if cfg is None:
        return parse_enabled_modules(os.environ.get("ENABLED_MODULES"))
    return cfg


def module_enabled(name: str) -> bool:
    """True si el módulo está activo (los módulos núcleo siempre lo están)."""
    return name not in OPTIONAL_MODULES or name in enabled_modules()


def disabled_prefixes() -> tuple[str, ...]:
    on = enabled_modules()
    return tuple(p for m, prefixes in OPTIONAL_MODULES.items() if m not in on for p in prefixes)


def link_is_enabled(link: str | None) -> bool:
    """False si el enlace apunta a un módulo apagado (para notificaciones viejas)."""
    if not link:
        return True
    path = link.split("?", 1)[0].split("#", 1)[0]
    if "://" in path:
        path = "/" + path.split("://", 1)[1].split("/", 1)[-1]
    return not any(path == p or path.startswith(p + "/") for p in disabled_prefixes())


def _endpoint_module(endpoint: str | None) -> str | None:
    if not endpoint:
        return None
    if endpoint in ENDPOINT_MODULE:
        return ENDPOINT_MODULE[endpoint]
    blueprint = endpoint.split(".", 1)[0]
    if blueprint in OPTIONAL_MODULES and blueprint != "search":
        return blueprint
    if blueprint == "print3d":
        return "print3d"
    return None


def register_module_guard(app) -> None:
    """Registra el candado: cualquier ruta de un módulo apagado responde 404."""
    app.config["ENABLED_MODULES"] = parse_enabled_modules(
        app.config.get("ENABLED_MODULES_RAW") or os.environ.get("ENABLED_MODULES")
    )
    app.jinja_env.globals["module_enabled"] = module_enabled

    @app.before_request
    def block_disabled_modules():
        module = _endpoint_module(request.endpoint)
        if module and not module_enabled(module):
            abort(404)
        return None


def visible_notification_filter(model):
    """Cláusula SQLAlchemy que oculta notificaciones que apuntan a módulos apagados."""
    from sqlalchemy import and_, not_, or_

    clauses = []
    for prefix in disabled_prefixes():
        clauses.append(model.link == prefix)
        clauses.append(model.link.like(prefix + "/%"))
        clauses.append(model.link.like(prefix + "?%"))
    if not clauses:
        return True  # sin filtro
    return or_(model.link.is_(None), not_(or_(*clauses)))
