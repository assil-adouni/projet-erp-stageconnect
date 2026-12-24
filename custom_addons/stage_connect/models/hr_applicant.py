import logging

import requests

from odoo import fields, models, _
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)

DEFAULT_WEBHOOK = 'http://n8n:5678/webhook/cv-analysis'


class HrApplicant(models.Model):
    _inherit = 'hr.applicant'

    ai_score = fields.Float(string="Score IA (0-100)", readonly=True, copy=False)
    ai_summary = fields.Text(string="Résumé IA", readonly=True, copy=False)
    ai_skills = fields.Char(string="Compétences détectées", readonly=True, copy=False)

    def action_analyze_with_ai(self):
        """Envoie la candidature au workflow n8n (analyse IA du CV)."""
        url = self.env['ir.config_parameter'].sudo().get_param(
            'stage_connect.n8n_cv_webhook', DEFAULT_WEBHOOK)
        for rec in self:
            payload = {'applicant_id': rec.id, 'job_id': rec.job_id.id}
            try:
                resp = requests.post(url, json=payload, timeout=10)
                resp.raise_for_status()
            except Exception as e:
                _logger.warning("Appel n8n échoué: %s", e)
                raise UserError(_("Impossible de joindre n8n (%s). Vérifiez que le workflow est actif.") % e)
            rec.message_post(body=_("Analyse IA demandée (workflow n8n)."))
        return True
