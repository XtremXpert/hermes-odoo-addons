# Part of the wazo_server Odoo module. See LICENSE for details.
"""Rattachement explicite d'un trunk au tenant."""

from odoo import fields
from odoo import models


class WazoVoipmsTrunk(models.Model):
    _inherit = "wazo.voipms.trunk"

    tenant_id = fields.Many2one(
        "wazo.server.tenant",
        string="Tenant Wazo",
        index=True,
        copy=False,
        ondelete="restrict",
        help="Tenant proprietaire du trunk. Vide hors installation multi-tenant.",
    )
