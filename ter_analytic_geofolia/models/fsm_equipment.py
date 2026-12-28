# 2026 Moval Agroingeniería
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html)

from odoo import fields, models


class FSMEquipment(models.Model):
    _inherit = "fsm.equipment"

    geofolia_external_id = fields.Char(
        string="Geofolia ID",
        index=True,
        copy=False,
        groups="ter_analytic_geofolia.group_geofolia_import",
        help="External ID from Geofolia (Equipments) import. Prevents duplicates.",
    )
    account_analytic_id = fields.Many2one(
        string="Analytic account",
        comodel_name="account.analytic.account",
        check_company=True,
        domain="[('company_id', 'in', [False, company_id])]",
    )

    _sql_constraints = [
        (
            "geofolia_fsm_equipment_external_id_uniq",
            "unique(geofolia_external_id)",
            "An equipment with this Geofolia ID already exists.",
        ),
        (
            "fsm_equipment_account_analytic_id_uniq",
            "unique(account_analytic_id)",
            "An equipment with this analytic account already exists.",
        ),
    ]
