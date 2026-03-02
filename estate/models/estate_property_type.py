from odoo import models, fields, api


class Estate_Property_Type(models.Model):
    _name = "estate.property.type"
    _description = "Estate Property Type"
    _order = 'sequence, name'

    name = fields.Char(string='Property Type', required=True)
    property_ids = fields.One2many("estate.property", 'property_type_id', string="Properties")
    sequence = fields.Integer('sequence')
    offer_ids = fields.One2many(
        "estate.property.offer",
        "property_type_id",
        string="Offers"
    )

    offer_count = fields.Integer(
        string="Offers",
        compute="_compute_offer_count"
    )

    @api.depends("offer_ids")
    def _compute_offer_count(self):
        for rec in self:
            rec.offer_count = len(rec.offer_ids)

    _sql_constraints = [
        ('unique_property_type', 'UNIQUE(name)', 'The type name must be unique.'),
    ]
