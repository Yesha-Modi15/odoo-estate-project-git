from odoo import models, fields
from odoo.exceptions import UserError

class EstateProperty(models.Model):
    _inherit = 'estate.property'

    invoice_id = fields.Many2one(
        'account.move',
        string='Invoice',
        readonly=True,
        copy=False
    )

    def action_sold(self):
        result = super().action_sold()

        for rec in self:
            if rec.buyer_id:
                # Find the first Sales Journal
                journal = self.env['account.journal'].search([('type', '=', 'sale')], limit=1)
                if not journal:
                    raise UserError("No Sales Journal found.")

                # Calculate invoice line amounts
                selling_line_amount = rec.selling_price * 0.06  # 6% of selling price
                admin_fee = 100.0

                invoice_vals = {
                    'partner_id': rec.buyer_id.id,
                    'move_type': 'out_invoice',  # draft customer invoice
                    'journal_id': journal.id,
                    'invoice_date': fields.Date.today(),
                    'invoice_line_ids': [
                        (0, 0, {   # first line: 6% of selling price
                            'name': f"Estate Commission (6% of {rec.selling_price})",
                            'quantity': 1,
                            'price_unit': selling_line_amount,
                        }),
                        (0, 0, {   # second line: administrative fee
                            'name': "Administrative Fee",
                            'quantity': 1,
                            'price_unit': admin_fee,
                        })
                    ]
                }

                # Create the draft invoice
                invoice = self.env['account.move'].create(invoice_vals)

                # Link the invoice to the property
                rec.invoice_id = invoice.id

        return result
