# -*- coding: utf-8 -*-
# 2026 Moval Agroingeniería
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

from odoo.tools.sql import table_kind


def migrate(cr, version):
    """Create the GIS parcel view when missing from an installed database."""
    if table_kind(cr, 'ter_gis_parcel_model') in ('v', 'm'):
        return

    cr.execute("""
        CREATE VIEW ter_gis_parcel_model AS (
            SELECT ROW_NUMBER() OVER() AS id, tgp.name,
                   postgis.st_asgeojson(tgp.geom) AS geom_geojson,
                   tp.id AS parcel_id,
                   tp.partner_id AS partner_id,
                   tp.active AS is_active
              FROM ter_gis_parcel tgp
              LEFT JOIN ter_parcel tp
                ON tgp.name = tp.name
             WHERE tp.partner_id IS NOT NULL
                OR tp.partner_id IS NULL
             ORDER BY tgp.name
        )
    """)
