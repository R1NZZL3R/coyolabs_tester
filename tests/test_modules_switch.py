import unittest

from flask import Flask

from app.modules import (
    OPTIONAL_MODULES,
    link_is_enabled,
    module_enabled,
    parse_enabled_modules,
    register_module_guard,
)


class ModuleSwitchTests(unittest.TestCase):
    def _app(self, enabled: str):
        app = Flask(__name__)
        app.config["ENABLED_MODULES_RAW"] = enabled
        register_module_guard(app)

        @app.get("/debts/x", endpoint="debts.home")
        def debts():
            return "debts"

        @app.get("/reservations/x", endpoint="reservations.home")
        def reservations():
            return "ok"

        @app.get("/reservations/t", endpoint="reservations.my_active_ticket")
        def ticket():
            return "ticket"

        return app

    def test_default_hides_optional_modules(self):
        self.assertEqual(parse_enabled_modules(""), frozenset())
        c = self._app("").test_client()
        self.assertEqual(c.get("/debts/x").status_code, 404)
        self.assertEqual(c.get("/reservations/t").status_code, 404)
        self.assertEqual(c.get("/reservations/x").status_code, 200)

    def test_enabling_modules(self):
        c = self._app("debts,inventory_requests").test_client()
        self.assertEqual(c.get("/debts/x").status_code, 200)
        self.assertEqual(c.get("/reservations/t").status_code, 200)

    def test_all_and_unknown(self):
        self.assertEqual(parse_enabled_modules("all"), frozenset(OPTIONAL_MODULES))
        self.assertEqual(parse_enabled_modules("nope, debts"), frozenset({"debts"}))

    def test_core_always_enabled_and_links(self):
        app = self._app("")
        with app.app_context():
            self.assertTrue(module_enabled("reservations"))
            self.assertFalse(module_enabled("debts"))
            self.assertFalse(link_is_enabled("/debts/my?x=1"))
            self.assertTrue(link_is_enabled("/reservations/admin"))
            self.assertTrue(link_is_enabled(None))


if __name__ == "__main__":
    unittest.main()
