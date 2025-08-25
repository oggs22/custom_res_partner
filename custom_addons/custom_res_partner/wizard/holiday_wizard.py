from odoo import models, fields, _

class HolidayWizard(models.TransientModel):
    _name = "holiday.wizard"
    _description = "Wizard to set holiday date for all partners"

    new_holiday_date = fields.Date(
        string="New Holiday Date",
        default=fields.Date.today,
        required=True
    )

    def action_update_all_holidays(self):
        """Update holiday date for all partners"""

        partners = self.env["res.partner"].search([])
        partners.write({"holiday_date": self.new_holiday_date})
        
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('✅ Update Successful'),
                'message': _('Holiday date updated for %d contacts') % len(partners),
                'type': 'success',
                'sticky': False,
                'next': {'type': 'ir.actions.act_window_close'}
            }
        }
