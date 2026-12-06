# Correo (Resend) y notificaciones push

Comandos para PowerShell, desde la raíz del proyecto, con el entorno de Python activado.

## Correo con Resend

La app lo usa para verificar cuentas, recuperar contraseña y avisar que una impresión 3D está
lista (`app/services/email_service.py`, que lee `RESEND_API_KEY` y `MAIL_DEFAULT_SENDER`).

1. Crea una cuenta en https://resend.com.
2. Remitente, una de dos:
   - **Solo para probar:** `onboarding@resend.dev`. Resend únicamente deja enviar al correo de tu
     propia cuenta.
   - **Para uso real:** en *Domains* agrega tu dominio y copia en tu DNS los registros que te
     muestre (SPF, DKIM y el MX de envío; DMARC es recomendable). Espera a que diga *Verified*.
3. En *API Keys* crea una clave con permiso de envío. Se muestra una sola vez.
4. En `.env` (no lo subas a Git):

   ```
   RESEND_API_KEY=tu_clave
   MAIL_DEFAULT_SENDER=onboarding@resend.dev
   ```

   `MAIL_DEFAULT_SENDER` es **solo la dirección**; la app le antepone `CoyoLabs <...>`.
5. Prueba (envía un correo real):

   ```
   python scripts/probar_correo.py tu@correo.com
   ```

Las variables `MAIL_SERVER`, `MAIL_USERNAME`, etc. de un `.env` antiguo ya no se usan.
La demo local (`demo.py`) no envía correos.

## Notificaciones push

1. Genera las claves (agrega al `.env` solo lo que falte):

   ```
   python scripts/generar_vapid.py --correo tu@correo.com
   ```

2. Reinicia la app.
3. Entra con una cuenta de alumno o superior, abre la campana y pulsa **Activar notificaciones**.
   Acepta el permiso del navegador.
4. Provoca un aviso para esa cuenta (por ejemplo, desde otra sesión de admin aprueba su
   reservación) y revisa que aparezca la notificación del sistema.

El navegador solo permite push con **HTTPS**, salvo en `localhost` o `127.0.0.1`. En un teléfono
necesitas la app publicada con HTTPS (en iPhone, además, agregada a la pantalla de inicio).
Si cambias las claves, cada usuario debe volver a activar las notificaciones.

## Errores comunes

| Síntoma | Causa probable |
|---|---|
| "RESEND_API_KEY no está configurada" | Falta en `.env` o no reiniciaste la app |
| Resend responde que solo puedes enviar a tu correo | Usas `onboarding@resend.dev`; verifica un dominio |
| "domain is not verified" | `MAIL_DEFAULT_SENDER` no pertenece al dominio verificado |
| Los enlaces del correo no abren | `APP_BASE_URL` no apunta a la dirección real de la app |
| "Push no configurado" (404 en `/notifications/push/public-key`) | Faltan las claves VAPID o no reiniciaste |
| No aparece la notificación | Permiso bloqueado en el navegador o en el sistema, o la página no es HTTPS |
