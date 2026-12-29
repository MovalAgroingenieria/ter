# 2026 Moval Agroingeniería
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html)

from odoo import fields, models


class AccountAnalyticPlan(models.Model):

    _inherit = "account.analytic.plan"

    company_id = fields.Many2one(
        string="Company",
        comodel_name="res.company"
    )
