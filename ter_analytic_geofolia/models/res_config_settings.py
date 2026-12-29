# 2026 Moval Agroingeniería
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html)

from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    geofolia_default_parcel_id = fields.Many2one(
        comodel_name="ter.parcel",
        related="company_id.geofolia_default_parcel_id",
        readonly=False,
        string="Geofolia default parcel",
    )
    geofolia_default_date_range_id = fields.Many2one(
        comodel_name="date.range",
        related="company_id.geofolia_default_date_range_id",
        readonly=False,
        domain=[("is_unit_use_type", "=", True)],
        string="Geofolia default date range",
    )
    geofolia_default_municipality_id = fields.Many2one(
        comodel_name="res.municipality",
        related="company_id.geofolia_default_municipality_id",
        readonly=False,
        string="Geofolia default municipality",
    )
    geofolia_default_fsm_location_id = fields.Many2one(
        comodel_name="fsm.location",
        related="company_id.geofolia_default_fsm_location_id",
        readonly=False,
        string="Geofolia default FSM location (activities)",
    )
    geofolia_default_harvested_product_id = fields.Many2one(
        comodel_name="product.product",
        related="company_id.geofolia_default_harvested_product_id",
        readonly=False,
        string="Geofolia default harvested product",
    )
    geofolia_default_analytic_account_id = fields.Many2one(
        comodel_name="account.analytic.account",
        related="company_id.geofolia_default_analytic_account_id",
        readonly=False,
        string="Geofolia default analytic account (timesheets)",
    )
    geofolia_default_company_id = fields.Many2one(
        comodel_name="res.company",
        related="company_id.geofolia_default_company_id",
        readonly=False,
        string="Geofolia default company (work orders)",
    )
    geofolia_default_use_type_id = fields.Many2one(
        comodel_name="ter.use_type",
        related="company_id.geofolia_default_use_type_id",
        readonly=False,
        string="Geofolia default crop",
    )
    geofolia_default_analytic_plan_id = fields.Many2one(
        comodel_name="account.analytic.plan",
        related="company_id.geofolia_default_analytic_plan_id",
        string="Geofolia default analytic plan",
        readonly=False,
        domain="[('company_id', 'in', [company_id, False])]",
    )
