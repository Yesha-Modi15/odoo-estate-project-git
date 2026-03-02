from odoo import models, fields, api
from datetime import timedelta
from odoo.exceptions import UserError

class Offer(models.Model):
    _name = "estate.property.offer"
    _description = "Estate Property Offer"
    _order = "price desc"

    price = fields.Float()
    status = fields.Selection(selection=[('accepted', 'Accepted'), ('refused', 'Refused')], copy=False, )
    partner_id = fields.Many2one("res.partner", required=True)
    property_id = fields.Many2one("estate.property", required=True, ondelete='cascade')
    validity = fields.Integer(string="Validity(days)", default='7')
    date_deadline = fields.Date(compute='_compute_deadline', inverse='_inverse_deadline', store=True)
    property_type_id = fields.Many2one(
        "estate.property.type",
        related="property_id.property_type_id",
        store=True,
        string="Property Type",
    )

    @api.depends('create_date', 'validity')
    def _compute_deadline(self):
          for rec in self:
              date = rec.create_date.date() if rec.create_date else fields.Date.today()
              rec.date_deadline = date + timedelta(days=rec.validity)

    def _inverse_deadline(self):
            for rec in self:
                if rec.date_deadline:
                    date = rec.create_date.date() if rec.create_date else fields.Date.today()
                    rec.validity = (rec.date_deadline - date).days

    @api.model
    def create(self, vals):
        property_id = vals.get('property_id')
        new_price = vals.get('price')

        if not property_id or not new_price:
            return super().create(vals)

        # Get highest existing offer
        highest_offer = self.search(
            [('property_id', '=', property_id)],
            order='price desc',
            limit=1
        )

        # Check if new offer is lower
        if highest_offer and new_price < highest_offer.price:
            raise UserError("You cannot create an offer lower than an existing offer.")

        offer = super().create(vals)

        property_record = offer.property_id

        # Only change state if property is still new
        if property_record.state == 'new':
            property_record.state = 'offer_received'

        return offer

    def action_accepted(self):
        for rec in self:
            property_record = rec.property_id

            if property_record.offer_ids.filtered(lambda o: o.status == 'accepted'):
                raise UserError("Only one offer can be accepted for a property.")

            rec.status = 'accepted'
            property_record.buyer_id = rec.partner_id
            property_record.selling_price = rec.price
            property_record.state = 'offer_accepted'

            other_offers = property_record.offer_ids.filtered(lambda o: o != rec)
            other_offers.write({'status': 'refused'})

    def action_refused(self):
        for rec in self:
            rec.status ='refused'

    _sql_constraints = [
        ('check_offer_price', 'CHECK(price > 0)', 'Offer Price must be strictly positive.'),
    ]
