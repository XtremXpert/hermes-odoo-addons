# Part of the wazo_base Odoo module. See LICENSE for details.
"""Adoption des groupes deplaces de wazo_tenant vers wazo_base.

Sans adoption, la mise a jour de wazo_tenant laisserait les groupes orphelins
et wazo_base en recreerait d'autres : les utilisateurs perdraient leurs droits.
Un pre-migration ne court pas a l'installation d'un module neuf ; un
pre_init_hook, si. Idempotent.
"""

MOVED_GROUPS = ("group_wazo_user", "group_wazo_manager")


def adopt_tenant_groups(env):
    """Renomme les xmlids des groupes de wazo_tenant vers wazo_base."""
    env.cr.execute(
        "UPDATE ir_model_data SET module = 'wazo_base' "
        "WHERE module = 'wazo_tenant' AND name IN %s",
        (MOVED_GROUPS,),
    )
