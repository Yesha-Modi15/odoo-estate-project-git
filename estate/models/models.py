# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import timedelta
from odoo.exceptions import UserError
from odoo.tools import float_utils

class TestModel(models.Model):
     _name = "estate.property"
     _description = "Test Model"
     _order = "id desc"

     name = fields.Char(string='Title', required=True)
     description = fields.Text()
     postcode = fields.Char(string='Postcode')
     date_availability = fields.Date(string='Available From', copy=False, default=lambda self: fields.Date.today() + timedelta(days=90))
     expected_price = fields.Float(string='Expected Price', required=True)
     selling_price = fields.Float(string='Selling Price', readonly=True, copy=False)
     bedrooms = fields.Integer(string='Bedrooms', default=2)
     living_area = fields.Integer(string='Living Area (sqm)')
     facades = fields.Integer()
     garage = fields.Boolean()
     garden = fields.Boolean()
     garden_area = fields.Integer(string='Garden Area(sqm)')
     garden_orientation = fields.Selection(selection=[('north', 'North'), ('south', 'South'), ('east', 'East'),
                                                      ('west', 'West')])
     active = fields.Boolean(default=False)
     state = fields.Selection(selection=[('new', 'New'), ('offer_received', 'Offer Received'),
                                         ('offer_accepted', 'Offer Accepted'), ('sold', 'Sold'),
                                         ('cancelled', 'Cancelled')], default='new')

     property_type_id = fields.Many2one("estate.property.type", string="Property Type")
     buyer_id = fields.Many2one("res.partner", string="Buyer", readonly=True, copy=False)
     salesperson_id = fields.Many2one("res.users", string="Salesman", default=lambda self: self.env.user)
     tags_id = fields.Many2many("estate.property.tag", string="Property Tags")
     offer_ids = fields.One2many("estate.property.offer", "property_id", string="Offer")
     total_area = fields.Float(string="Total Area (sqm)", compute="_compute_total_area")
     best_price = fields.Float(string='Best Offer', compute='_compute_best_price')

     @api.depends('living_area', 'garden_area')
     def _compute_total_area(self):
          for rec in self:
               rec.total_area = rec.living_area + rec.garden_area


     @api.depends('offer_ids.price')
     def _compute_best_price(self):
          for rec in self:
               rec.best_price = max(rec.offer_ids.mapped('price'), default=0.0)



     @api.onchange('garden')
     def _onchange_garden(self):
          if self.garden is True:
               self.garden_area = 10
               self.garden_orientation = 'north'
          else:
               self.garden_area = 0
               self.garden_orientation = False


     def action_sold(self):
          for rec in self:
             if rec.state == 'cancelled':
                  raise UserError("Cancelled property can't be sold.")
             rec.state = 'sold'


     def action_cancel(self):
          for rec in self:
               if rec.state == 'sold':
                    raise UserError("Sold property can't be cancelled")
               rec.state = 'cancelled'

     _sql_constraints = [
          ('check_expected_price',
           'CHECK(expected_price > 0)',
           'Expected Price must be strictly positive.'),
          ('check_selling_price',
           'CHECK(selling_price IS NULL OR selling_price >= 0)',
           'Selling Price must be positive.'),
     ]

     @api.constrains('selling_price', 'expected_price')
     def _check_selling_price(self):
          for rec in self:
               if rec.selling_price == 0:
                    continue

               min_price = rec.expected_price * 0.9


               if float_utils.float_compare(rec.selling_price, min_price, precision_digits=2) < 0:
                    raise UserError(
                         f"Selling price ({rec.selling_price}) cannot be lower than 90% of expected price ({min_price})."
                    )

     @api.ondelete(at_uninstall=False)
     def _check_state_before_delete(self):
          for rec in self:
               if rec.state not in('new', 'cancelled'):
                    raise UserError('Only New and Cancelled Properties can be deleted.')
