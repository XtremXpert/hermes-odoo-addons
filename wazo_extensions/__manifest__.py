# Part of the wazo_extensions Odoo module. See LICENSE for details.
{
    "name": "Téléphonie Wazo — extensions",
    "category": "Productivity",
    "summary": """Files, IVR, parkings, conférences, groupes de sonnerie et boîtes vocales""",
    "version": "20.0.1.0.0",
    "development_status": "Beta",
    "depends": ["wazo_base", "wazo_tenant"],
    "data": [
        "security/ir.access.csv",
        "wizards/wazo_context_inventory_views.xml",
        "views/wazo_objects_views.xml",
        "views/wazo_ring_group_views.xml",
        "views/wazo_extensions_menus.xml",
    ],
    "author": "Benoît Vézina, Diverse-Cité",
    "website": "https://github.com/XtremXpert/hermes-odoo-addons",
    "maintainers": ["XtremXpert"],
    "license": "LGPL-3",
    "installable": True,
    "application": False,
    "auto_install": False,
}
