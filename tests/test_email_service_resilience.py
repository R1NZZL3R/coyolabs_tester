import unittest
from unittest.mock import patch

from app.services import email_service


class EmailServiceResilienceTests(unittest.TestCase):
    def test_send_verification_email_degrades_when_provider_missing(self):
        # Se simula que resend no está instalado, esté o no en el entorno.
        with patch.object(email_service, "resend", None), self.assertRaises(RuntimeError) as ctx:
            email_service.send_verification_email("demo@utpn.edu.mx", "https://example.test/verify")

        self.assertIn("Proveedor de correo no disponible", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
