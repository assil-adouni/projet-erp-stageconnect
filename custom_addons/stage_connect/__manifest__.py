{
    'name': 'StageConnect',
    'version': '19.0.1.0.0',
    'summary': 'Recrutement, stages et conventions avec automatisation IA (n8n)',
    'category': 'Human Resources/Recruitment',
    'author': 'Groupe StageConnect - ISG Sousse',
    'license': 'LGPL-3',
    'depends': ['hr_recruitment', 'website_hr_recruitment', 'crm', 'hr', 'portal', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'views/stage_convention_views.xml',
        'views/hr_applicant_views.xml',
        'views/stage_company_views.xml',
        'views/menus.xml',
    ],
    'application': True,
    'installable': True,
}
