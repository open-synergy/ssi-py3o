# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/lgpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestBaseTemplate(YamlTransactionCase):
    """Cover ``py3o_is_odt_template`` of py3o ``ir.actions.report``."""

    def test_base_template(self):
        """Run the YAML scenarios on detecting ODT report templates."""
        self.run_yaml_scenario("test_base_template.yaml")
