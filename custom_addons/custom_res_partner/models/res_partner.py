from odoo import models, fields, api
from datetime import date

class ResPartner(models.Model):
    _inherit = "res.partner"

    holiday_date = fields.Date(string="Holiday Date")
    leave_type = fields.Selection(
        [("full_day", "Full Day"), ("half_day", "Half Day")],
        string="Leave Type"
    )
    enable_holiday = fields.Boolean(string="Enable Holiday")
    leave_hours = fields.Integer(
        string="Leave Hours",
        compute="_compute_leave_hours",
        store=True,
        readonly=True
    )

    @api.depends("leave_type")
    def _compute_leave_hours(self):
        """Compute leave hours based on leave type"""
        for partner in self:
            if partner.leave_type == "half_day":
                partner.leave_hours = 4
            elif partner.leave_type == "full_day":
                partner.leave_hours = 8
            else:
                partner.leave_hours = 0
                
    def update_holiday_date(self):
        """
        Daily cron job to update holiday date for enabled partners.
        This method is called on the 'res.partner' model by the cron.
        """
        target_date = date(2026, 2, 5)

        enabled_partners = self.search([('enable_holiday', '=', True)])
        enabled_partners.write({'holiday_date': target_date})
        
        disabled_partners = self.search([
            ('enable_holiday', '=', False),
        ])
        disabled_partners.write(
            {
                'holiday_date': False,
                'leave_type': False,
                'enable_holiday': False,
                'leave_hours': 0
            }
        )
