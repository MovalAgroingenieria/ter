# -*- coding: utf-8 -*-
# 2026 Moval Agroingeniería
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).


def migrate(cr, version):
    """Ensure the ter_gis_parcel_model SQL view exists.

    In some production installations the post_init_hook created the GIS
    tables (ter_gis_parcel, ter_gis_property) but failed before creating
    the SQL view ter_gis_parcel_model, causing repeated errors:
        Model ter.gis.parcel.model has no table.

    This migration recreates the view so that the model has a backing
    table regardless of whether the post_init_hook ran successfully.
    """
    cr.execute("""
        CREATE OR REPLACE VIEW ter_gis_parcel_model AS (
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
