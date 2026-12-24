from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class StageConvention(models.Model):
    _name = 'stage.convention'
    _description = 'Convention de stage'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'id desc'

    name = fields.Char(string="Référence", default='Nouveau', readonly=True, copy=False)
    student_name = fields.Char(string="Étudiant", required=True, tracking=True)
    student_email = fields.Char(string="E-mail étudiant")
    company_id = fields.Many2one('res.partner', string="Entreprise",
                                 domain=[('is_stage_partner', '=', True)],
                                 required=True, tracking=True)
    job_id = fields.Many2one('hr.job', string="Offre de stage")
    applicant_id = fields.Many2one('hr.applicant', string="Candidature")
    subject = fields.Text(string="Sujet du stage")
    date_start = fields.Date(string="Date de début", required=True)
    date_end = fields.Date(string="Date de fin", required=True)
    academic_tutor = fields.Char(string="Tuteur de l'établissement")
    company_tutor = fields.Char(string="Tuteur en entreprise")
    state = fields.Selection([
        ('draft', 'Brouillon'),
        ('sent', 'Envoyée'),
        ('signed', 'Signée'),
        ('ongoing', 'En cours'),
        ('done', 'Terminée'),
    ], string="Statut", default='draft', tracking=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'Nouveau') == 'Nouveau':
                vals['name'] = self.env['ir.sequence'].next_by_code('stage.convention') or 'Nouveau'
        return super().create(vals_list)

    @api.constrains('date_start', 'date_end')
    def _check_dates(self):
        for rec in self:
            if rec.date_start and rec.date_end and rec.date_end < rec.date_start:
                raise ValidationError(_("La date de fin doit être postérieure à la date de début."))

    def action_send(self):
        self.write({'state': 'sent'})

    def action_sign(self):
        self.write({'state': 'signed'})

    def action_start(self):
        self.write({'state': 'ongoing'})

    def action_done(self):
        self.write({'state': 'done'})

    def action_draft(self):
        self.write({'state': 'draft'})
