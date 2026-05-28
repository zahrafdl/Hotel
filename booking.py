#!/usr/bin/python
#-*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError

class account_move(models.Model):
    """{ "menu": 0}"""

    _name = "account.move"
    _description = "account.move"


    def action_reload_view(self):
        pass


    _inherit = "account.move"


    deposit_journal_id = fields.Many2one(comodel_name="sale.order",  string=_("Deposit Journal"))
