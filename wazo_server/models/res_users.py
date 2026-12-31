# Part of the wazo_server Odoo module. See LICENSE for details.
"""Rattachement d'un compte Odoo a son tenant Wazo."""

from odoo import fields
from odoo import models


class ResUsers(models.Model):
    _inherit = "res.users"

    wazo_tenant_id = fields.Many2one(
        "wazo.server.tenant",
        string="Tenant Wazo",
        index=True,
        copy=False,
        ondelete="set null",
        help="Tenant auquel ce compte appartient. Vide pour un administrateur, "
             "qui voit tous les tenants. Un compte rattache ne voit que le sien.",
    )
