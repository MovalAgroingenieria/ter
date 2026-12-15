# 2026 Moval Agroingeniería
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html)

from odoo import api, fields, models


class GeofoliaOperationExclusion(models.Model):
    """Rule to skip Geofolia activities by their ``OperationName``.

    Excluded activities are kept in the import lines (with their JSON) but
    no field service order nor analytic line is generated for them.
    """

    _name = "geofolia.operation.exclusion"
    _description = "Geofolia Operation Exclusion Rule"
    _order = "sequence, id"
    _check_company_auto = True

    sequence = fields.Integer(default=10)
    name = fields.Char(
        string="Text",
        required=True,
        help="Text searched in the Geofolia OperationName. Case and accents "
        "are ignored.",
    )
    match_type = fields.Selection(
        selection=[
            ("contains", "Contains"),
            ("starts_with", "Starts with"),
            ("equals", "Is equal to"),
        ],
        default="contains",
        required=True,
    )
    company_id = fields.Many2one(
        "res.company", required=True, default=lambda self: self.env.company
    )
    active = fields.Boolean(default=True)
    note = fields.Text()

    def _matches(self, operation_name):
        """Return True if ``operation_name`` matches this rule."""
        self.ensure_one()
        # pylint: disable=protected-access
        normalize = self.env["geofolia.crop.mapping"]._normalize_name
        value = normalize(operation_name)
        text = normalize(self.name)
        if not value or not text:
            return False
        if self.match_type == "equals":
            return value == text
        if self.match_type == "starts_with":
            return value.startswith(text)
        return text in value

    @api.model
    def _find_rule(self, operation_name, company):
        """Return the first active rule of ``company`` matching the name."""
        rules = self.search([("company_id", "=", company.id)])
        for rule in rules:
            if rule._matches(operation_name):  # pylint: disable=protected-access
                return rule
        return self.browse()
