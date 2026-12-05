# Pendientes que dependen de una decisión o dato del propietario

- **Aviso de privacidad y términos** (`app/templates/legal/`): completar los huecos entre corchetes
  (correo del área responsable y demás datos). No se inventó ninguno.
- **Logo de los PDF de reportes**: decidir si se queda el logo anterior. No se cambiaron PDF ni correos.
- **Dónde se publicará la app**: define servidor, dominio, HTTPS y `APP_BASE_URL`.
- **Adeudos**: decidir qué pasa con el módulo; hoy funciona y no se quitó.
- **Rotar `RA_API_KEY`**: la versión anterior de `.env.example` traía una clave que parece real y
  sigue en el historial de Git.
- **Archivos de usuarios versionados** (`app/static/uploads/`, incluye firmas): confirmar si son
  datos reales; si lo son, conviene sacarlos del repositorio y de su historial.
- **Servicios externos**: cuenta de Resend con remitente verificado y claves VAPID para push.
- **PostgreSQL**: falta probar `docs/instalacion.md` en una base real. El índice único parcial de
  `profile_change_requests` (flujo ya retirado) no se crea en instalaciones nuevas.
- **Reglas a revisar** (se dejaron como están): solo SUPERADMIN puede eliminar usuarios o cambiar
  roles existentes, y `create_admin.py` crea un ADMIN, no un SUPERADMIN: en una instalación nueva no hay forma
  de obtener el primer SUPERADMIN desde la app.
