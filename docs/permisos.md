# Permisos

La app protege las rutas de dos formas: por jerarquía de rol (`min_role_required`) y, solo en
Adeudos, además por permiso (`permission_required`), que se guarda en las tablas `permissions` y
`role_permissions`. Si esas tablas están vacías, Adeudos responde 403 a todos.

Se llenan con (se puede repetir sin duplicar nada):

```
python scripts/seed_permissions.py
```

Jerarquía: PENDING < STUDENT < TEACHER < STAFF < ADMIN < SUPERADMIN.

| Permiso | Ruta | Rol mínimo de la ruta | Roles que lo reciben |
|---|---|---|---|
| `debts.view_own` | `GET /debts/my` | STUDENT | STUDENT, TEACHER, STAFF, ADMIN, SUPERADMIN |
| `debts.view_all` | `GET /debts/admin`, `GET /debts/admin/<id>` | ADMIN | ADMIN, SUPERADMIN |
| `debts.create` | `GET/POST /debts/admin/create` | ADMIN | ADMIN, SUPERADMIN |
| `debts.close` | `POST /debts/admin/<id>/close` | ADMIN | ADMIN, SUPERADMIN |

`GET /debts/` solo exige STUDENT y redirige a la lista que corresponde al rol.
PENDING no recibe ningún permiso.
