# -*- coding: utf-8 -*-

from odoo import models, fields, api

class MitPartnerInherit(models.Model):
    _inherit = 'res.partner'

    point = fields.Integer()
