from odoo import fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    is_stage_partner = fields.Boolean(string="Entreprise partenaire (stages)")
    stage_sector = fields.Char(string="Secteur d'activité")
