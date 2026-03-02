from odoo import models, fields


class Tags(models.Model):
    _name = 'estate.property.tag'
    _description = 'Property Tags'
    _order = 'name'

    name = fields.Char(string="Tag", required=True)
    color = fields.Integer(string='Color')

    _sql_constraints = [
        ('unique_tag', 'UNIQUE(name)', 'The tag name must be unique.'),
    ]
