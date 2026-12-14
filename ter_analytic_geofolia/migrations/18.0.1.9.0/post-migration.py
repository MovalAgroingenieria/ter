# 2026 Moval Agroingeniería
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html)


def migrate(cr, version):
    """Backfill the original Geofolia name of the existing use units.

    The name comes from the most recent Fields import line with the same
    Geofolia ID. Units that already have a Geofolia name are left untouched.
    """
    cr.execute(
        """
        UPDATE ter_use_unit unit
           SET geofolia_name = line.name
          FROM (
                SELECT DISTINCT ON (external_uuid) external_uuid, TRIM(name) AS name
                  FROM geofolia_import_line
                 WHERE external_uuid IS NOT NULL
                   AND COALESCE(TRIM(name), '') <> ''
              ORDER BY external_uuid, id DESC
               ) line
         WHERE unit.geofolia_external_id = line.external_uuid
           AND unit.geofolia_name IS NULL
        """
    )
