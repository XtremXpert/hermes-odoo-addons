# Part of the wazo_base Odoo module. See LICENSE for details.
{
    "name": "Téléphonie Wazo — socle",
    "category": "Productivity",
    "summary": """Client API Wazo, modèle de tenant, groupes et ponts Odoo""",
    "version": "20.0.1.0.0",
    "development_status": "Beta",
    "depends": ["base", "web"],
    "data": [
        "security/wazo_groups.xml",
        "security/ir.access.csv",
        "views/res_config_settings_views.xml",
        "views/wazo_tenant_views.xml",
    ],
    "author": "Benoît Vézina, Diverse-Cité",
    "website": "https://github.com/XtremXpert/hermes-odoo-addons",
    "maintainers": ["XtremXpert"],
    "license": "LGPL-3",
    "installable": True,
    "application": False,
    "auto_install": False,
    "pre_init_hook": "adopt_tenant_groups",
}
