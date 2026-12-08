from odoo import fields, models


class Tratamiento(models.Model):
    _name = 'equipo.tratamiento'
    _description = 'Tratamientos de VETNico'

    name = fields.Char(string='Nombre', required=True)
    descripcion = fields.Text(string='Descripción')
    frecuencia = fields.Char(string='Frecuencia')
    precio = fields.Float(string='Precio')