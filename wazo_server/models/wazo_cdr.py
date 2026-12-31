# Part of the wazo_server Odoo module. See LICENSE for details.
"""Rattachement du journal d'appels au tenant qui l'a produit."""

from odoo import fields
from odoo import models


class WazoCdr(models.Model):
    _inherit = "wazo.cdr"

    tenant_id = fields.Many2one(
        "wazo.server.tenant",
        string="Tenant Wazo",
        index=True,
        copy=False,
        ondelete="restrict",
        help="Tenant auquel cet appel appartient. Vide sur une installation "
             "d'un seul tenant, qui n'a pas de dimension multi-tenant.",
    )
