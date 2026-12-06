"""Genera las claves VAPID de las notificaciones push y agrega al .env solo las que falten.

Uso (desde la raíz del proyecto):  python scripts/generar_vapid.py --correo tu@correo.com
No modifica valores existentes y nunca muestra la clave privada.
"""
import argparse
import base64
import os

from cryptography.hazmat.primitives import serialization
from py_vapid import Vapid

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DEFAULT_SUBJECT = "mailto:admin@coyolabs.local"


def _b64(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()


def new_key_pair() -> tuple[str, str]:
    vapid = Vapid()
    vapid.generate_keys()
    public = vapid.public_key.public_bytes(
        serialization.Encoding.X962, serialization.PublicFormat.UncompressedPoint
    )
    private = vapid.private_key.private_numbers().private_value.to_bytes(32, "big")
    return _b64(public), _b64(private)


def write_missing(env_path: str, email: str | None = None) -> list[str]:
    """Agrega las variables VAPID que falten y devuelve sus nombres."""
    content = ""
    if os.path.exists(env_path):
        with open(env_path, encoding="utf-8", newline="") as fh:
            content = fh.read()
    values = {}
    for line in content.splitlines():
        name, separator, value = line.partition("=")
        if separator:
            values[name.strip()] = value.strip()

    public_present = bool(values.get("VAPID_PUBLIC_KEY"))
    private_present = bool(values.get("VAPID_PRIVATE_KEY"))
    if public_present != private_present:
        raise SystemExit("El .env tiene solo una de las dos claves VAPID. Borra esa línea y vuelve a ejecutar.")

    wanted = {}
    if not public_present:
        wanted["VAPID_PUBLIC_KEY"], wanted["VAPID_PRIVATE_KEY"] = new_key_pair()
    if not values.get("VAPID_CLAIMS_SUBJECT"):
        wanted["VAPID_CLAIMS_SUBJECT"] = f"mailto:{email}" if email else DEFAULT_SUBJECT
    if not wanted:
        return []

    newline = "\r\n" if "\r\n" in content else "\n"
    # Quita las líneas vacías ("VAPID_X=") que se van a rellenar.
    lines = [line for line in content.splitlines() if line.partition("=")[0].strip() not in wanted]
    lines += [f"{name}={value}" for name, value in wanted.items()]
    with open(env_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(newline.join(lines) + newline)
    return list(wanted)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--correo", help="Correo de contacto para VAPID_CLAIMS_SUBJECT")
    args = parser.parse_args()
    env_path = os.path.join(BASE_DIR, ".env")
    added = write_missing(env_path, args.correo)
    if not added:
        print("No faltaba nada; el .env no se modificó.")
    else:
        print("Agregado al .env:", ", ".join(added))
        with open(env_path, encoding="utf-8") as fh:
            for line in fh:
                if line.startswith("VAPID_PUBLIC_KEY="):
                    print("Clave pública:", line.split("=", 1)[1].strip())
