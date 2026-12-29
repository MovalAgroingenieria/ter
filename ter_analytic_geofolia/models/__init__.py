# 2026 Moval Agroingeniería
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html)
# isort: skip_file
# Import order is significant: abstract models must load before the concrete
# models that inherit them, so do NOT alphabetically sort this file.
#  - "geofolia.import.base.line" before the import line models.
#  - "fsm.order.usage.mixin" before the three usage models.

from . import geofolia_import_base_line
from . import fsm_order_usage_mixin
from . import (
    account_analytic_line,
    account_analytic_plan,
    fsm_equipment,
    fsm_location,
    fsm_order,
    fsm_order_equipment_usage,
    fsm_order_harvest_usage,
    fsm_order_person_usage,
    fsm_order_product_usage,
    fsm_order_source_usage,
    fsm_order_worked_unit,
    fsm_person,
    geofolia_crop_mapping,
    geofolia_import_activity_employee_line,
    geofolia_import_activity_line,
    geofolia_import_employee_line,
    geofolia_import_equipment_line,
    geofolia_import_harvested_product_line,
    geofolia_import_job,
    geofolia_import_line,
    geofolia_import_partner_line,
    geofolia_import_product_line,
    geofolia_operation_exclusion,
    geofolia_rn_target_code,
    hr_employee,
    product_category,
    product_product,
    res_company,
    res_config_settings,
    res_partner,
    ter_parcel,
    ter_use_unit,
    timesheets_analysis_report,
)
