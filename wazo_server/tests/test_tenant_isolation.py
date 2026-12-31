# Part of the wazo_server Odoo module. See LICENSE for details.
"""L'isolation : un compte rattache a un tenant ne voit que le sien."""

from odoo.exceptions import AccessError
from odoo.tests import TransactionCase
from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestTenantIsolation(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        Tenant = cls.env["wazo.server.tenant"]
        cls.tenant_a = Tenant.create({"name": "Isolation A", "slug": "isoa"})
        cls.tenant_b = Tenant.create({"name": "Isolation B", "slug": "isob"})
        Users = cls.env["res.users"].with_context(no_reset_password=True)
        grp_base = cls.env.ref("base.group_user")
        grp_user = cls.env.ref("wazo_base.group_wazo_user")
        grp_mgr = cls.env.ref("wazo_base.group_wazo_manager")
        cls.user_a = Users.create({
            "name": "Iso A",
            "login": "iso_a_tenant",
            "group_ids": [(6, 0, [grp_base.id, grp_user.id])],
            "wazo_tenant_id": cls.tenant_a.id,
        })
        cls.manager = Users.create({
            "name": "Iso Mgr",
            "login": "iso_mgr_tenant",
            "group_ids": [(6, 0, [grp_base.id, grp_user.id, grp_mgr.id])],
        })

    def test_tenant_user_ne_voit_que_son_tenant(self):
        vus = self.env["wazo.server.tenant"].with_user(self.user_a).search([])
        self.assertEqual(vus, self.tenant_a, "un compte rattache ne doit voir que son tenant")

    def test_gestionnaire_voit_tous_les_tenants(self):
        vus = self.env["wazo.server.tenant"].with_user(self.manager).search([])
        self.assertIn(self.tenant_a, vus)
        self.assertIn(self.tenant_b, vus)

    def test_compte_rattache_ne_peut_pas_creer_un_autre_tenant(self):
        with self.assertRaises(AccessError):
            self.env["wazo.server.tenant"].with_user(self.user_a).create(
                {"name": "Intrus", "slug": "intrus"}
            )

    def test_cdr_filtre_par_tenant(self):
        cdr = self.env["wazo.cdr"]
        cdr.create({"wazo_cdr_id": 990001, "tenant_id": self.tenant_a.id})
        cdr.create({"wazo_cdr_id": 990002, "tenant_id": self.tenant_b.id})
        vus = cdr.with_user(self.user_a).search([("wazo_cdr_id", "in", [990001, 990002])])
        self.assertEqual(len(vus), 1)
        self.assertEqual(vus.tenant_id, self.tenant_a)
        tous = cdr.search([("wazo_cdr_id", "in", [990001, 990002])])
        self.assertEqual(len(tous), 2, "le gestionnaire doit voir les deux")
