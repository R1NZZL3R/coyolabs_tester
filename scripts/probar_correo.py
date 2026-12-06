"""Envía un correo de prueba con Resend usando la configuración del .env.

Uso (desde la raíz del proyecto):  python scripts/probar_correo.py destinatario@ejemplo.com
Envía un correo REAL.
"""
import os
import sys

from dotenv import load_dotenv

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def main() -> None:
    if len(sys.argv) != 2 or "@" not in sys.argv[1]:
        raise SystemExit("Uso: python scripts/probar_correo.py destinatario@ejemplo.com")
    load_dotenv(os.path.join(BASE_DIR, ".env"))
    missing = [name for name in ("RESEND_API_KEY", "MAIL_DEFAULT_SENDER") if not (os.getenv(name) or "").strip()]
    if missing:
        raise SystemExit("Falta en .env: " + ", ".join(missing) + ". Revisa docs/correo_y_push.md.")
    try:
        import resend
    except ModuleNotFoundError:
        raise SystemExit("Falta el paquete resend: pip install -r requirements.txt")

    resend.api_key = os.environ["RESEND_API_KEY"].strip()
    try:
        result = resend.Emails.send({
            "from": f"CoyoLabs <{os.environ['MAIL_DEFAULT_SENDER'].strip()}>",
            "to": [sys.argv[1]],
            "subject": "Prueba de correo de CoyoLabs",
            "text": "Si lees esto, el envío con Resend funciona.",
        })
    except Exception as error:
        raise SystemExit(f"Resend rechazó el envío: {error}")
    print("Enviado. Identificador:", result.get("id"))


if __name__ == "__main__":
    main()
