from odoo import fields, models


class OdooShDemo(models.Model):
    _name = "odoo.sh.demo"
    _description = "Odoo SH Demo"

    name = fields.Char(string="Name", required=True)
    description = fields.Text(string="Description")
    active = fields.Boolean(default=True)