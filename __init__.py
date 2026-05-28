#!/usr/bin/python
#-*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError

class room(models.Model):
    """
    {
    "menu" : 1,
    "sequence" : 2,
    "first_view_mode": "kanban"
    }
    """

    _name = "smk.room"
    _description = "smk.room"


    def action_reload_view(self):
        pass

    name = fields.Char( required=True, copy=False, string=_("Name"))
    is_available = fields.Boolean( string=_("Is Available"), default=True)
    description = fields.Text( string=_("Description"))
    image = fields.Binary( string=_("Image"))


    def copy(self, default=None):
        default = dict(default or {})
        default.update({
            'name': self.name + ' (Copy)'
        })
        return super(room, self).copy(default)

    amenity_ids = fields.Many2many(comodel_name="product.template",  string=_("Amenity"))
    room_type_id = fields.Many2one(comodel_name="product.product",  string=_("Room Type"))
