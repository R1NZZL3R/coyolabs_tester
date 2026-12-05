# Instalación con PostgreSQL

> Verificado: las dependencias de la app, la creación de tablas, el script de permisos,
> `create_admin.py` y el inicio de sesión se probaron con **SQLite**.
> **No** se ha probado con PostgreSQL (no está instalado en la PC de desarrollo).

Comandos para PowerShell, desde la raíz del proyecto.

## 1. PostgreSQL
Instálalo desde https://www.postgresql.org/download/windows/ y crea la base:

```
psql -U postgres -c "CREATE DATABASE lab_system;"
```

## 2. Entorno de Python

```
python -m venv .venv
```

```
.\.venv\Scripts\Activate.ps1
```

```
pip install -r requirements.txt
```

## 3. Configuración

```
Copy-Item .env.example .env
```

Edita `.env`: `SECRET_KEY`, `SECURITY_PASSWORD_SALT`, datos `DB_*`, correo (`RESEND_API_KEY`,
`MAIL_DEFAULT_SENDER`), `APP_BASE_URL`, `RA_API_KEY` y, si quieres notificaciones push, `VAPID_*`.

## 4. Base de datos

**Base nueva y vacía** (crea tablas, permisos, carreras y niveles):

```
python scripts/init_db.py
```

**Base que ya tiene datos** (haz un respaldo antes):

```
flask --app run db upgrade
```

```
python scripts/seed_permissions.py
```

En una base vacía **no** uses `db upgrade`: las migraciones dan por hechas tablas que ninguna crea
(`notifications`, `lab_tickets`, `ticket_items`, `reservation_items`, `permissions`,
`role_permissions`) y fallan.

## 5. Primer administrador
Pon en `.env` `BOOTSTRAP_ADMIN_EMAIL` y `BOOTSTRAP_ADMIN_PASSWORD` (mínimo 10 caracteres), ejecuta
y después borra esos dos valores:

```
python create_admin.py
```

## 6. Inventario (opcional)
Con los Excel en `data/inventarios`:

```
python scripts/import_inventory.py
```

## 7. Arrancar

```
flask --app run run
```

Las notificaciones en vivo funcionan con un solo proceso (no uses varios *workers*).
`flask run` es solo para pruebas; para publicar hace falta un servidor de producción y HTTPS.
