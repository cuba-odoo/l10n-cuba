from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    company_registry = fields.Char(string="Company Registry")
