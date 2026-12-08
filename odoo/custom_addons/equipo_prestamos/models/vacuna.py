from odoo import fields, models


class Vacuna(models.Model):
    _name = 'equipo.vacuna'
    _description = 'Vacunas de VETNico'

    name = fields.Char(string='Nombre', required=True)
    laboratorio = fields.Char(string='Laboratorio')
    dosis = fields.Char(string='Dosis')
    precio = fields.Float(string='Precio')