from odoo import models, fields

class CustomHelpdeskTicket(models.Model):
    _name = "custom.helpdesk.ticket"
    _description = "Custom Helpdesk"

    name = fields.Char(string="Name", required=True)
    company = fields.Char(string="Company")
