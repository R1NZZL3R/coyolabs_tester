# Interruptor de módulos

La app está en modo "solo reservaciones de laboratorios". Los demás módulos NO están borrados
(código y datos intactos); están apagados para todos los roles: ocultos en menús/dashboards y
con 404 en sus rutas y API.

- Siempre activos (núcleo): acceso, perfil, notificaciones, usuarios y roles, inicio, panel y **reservaciones**.
- Apagados por defecto: `inventory`, `inventory_requests`, `debts`, `lostfound`, `software`, `print3d`,
  `reports`, `ra_client`, `forum`, `admin_extra_requests`, `api`, `search` (búsqueda rápida del panel).

Para reactivar, define `ENABLED_MODULES` en `.env` y reinicia:

    ENABLED_MODULES=inventory,debts      # solo esos
    ENABLED_MODULES=all                  # todos

Lógica central: `app/modules.py`. En plantillas usa `{% if module_enabled('debts') %}`.
Con `debts` apagado, un adeudo existente no bloquea nuevas reservaciones.
La gestión de tickets de material dentro de reservaciones depende de `inventory_requests`.
