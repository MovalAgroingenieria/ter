# 2026 Moval Agroingeniería
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html)

from types import SimpleNamespace
from unittest.mock import Mock, patch

from odoo.exceptions import ValidationError
from odoo.tests.common import TransactionCase

from odoo.addons.base_ter import hooks


class TestPostgisHooks(TransactionCase):
    def test_existing_postgis_does_not_change_extension_or_grants(self):
        cr = Mock()
        cr.fetchone.return_value = ("postgis", True)
        env = SimpleNamespace(cr=cr, _=lambda message: message)
        with (
            patch.object(hooks, "_set_search_path") as set_search_path,
            patch.object(hooks, "_geometry_type_exists_any_schema", return_value=True),
        ):
            hooks._ensure_postgis(env)
        set_search_path.assert_called_once_with(env)
        self.assertEqual(cr.execute.call_count, 1)

    def test_existing_postgis_without_usage_reports_missing_privilege(self):
        cr = Mock()
        cr.fetchone.return_value = ("postgis", False)
        env = SimpleNamespace(cr=cr, _=lambda message: message)
        with self.assertRaisesRegex(ValidationError, "USAGE"):
            hooks._ensure_postgis(env)
        self.assertEqual(cr.execute.call_count, 1)

    def test_configured_search_path_does_not_alter_database(self):
        cr = Mock()
        cr.fetchone.return_value = (["public", "postgis"],)
        hooks._set_search_path(SimpleNamespace(cr=cr))
        self.assertEqual(cr.execute.call_count, 2)
