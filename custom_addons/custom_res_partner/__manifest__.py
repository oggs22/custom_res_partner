{
    "name": "Custom Res Partner",
    "version": "1.0",
    "author": "Oriana Graterol",
    "depends": ["base"],
    "category": "Custom",
    "description": """
        Module to extend res.partner with holiday fields and permissions.
        - Adds holiday fields like 'Holiday Date', 'Leave Type', and 'Enable Holiday'
        - Restricts access to 'Leave Type' and 'Enable Holiday'
        - Daily cron job to update holiday date
        - Wizard to set holiday for all partners
    """,
    "data": [
        "security/ir.model.access.csv",
        "views/res_partner_views.xml",
        "views/holiday_wizard_views.xml",
        "data/ir_cron.xml"
    ],
    "installable": True,
    "application": False,
    'license': 'LGPL-3',
}
