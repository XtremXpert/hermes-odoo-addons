# Part of the wazo_server Odoo module. See LICENSE for details.
"""Inventaire des postes, vu par le tenant de l'utilisateur."""

from odoo import fields
from odoo import models

from odoo.addons.wazo_base.services.wazo_client import WazoClient


class WazoExtensionInventory(models.TransientModel):
    _inherit = "wazo.extension.inventory"

    tenant_id = fields.Many2one(
        "wazo.server.tenant",
        string="Tenant Wazo",
        index=True,
        ondelete="cascade",
    )

    def _wazo_client_inventaire(self):
        tenant = self.env.user.wazo_tenant_id
        return WazoClient(self.env, tenant_id=tenant.remote_uuid or None)
