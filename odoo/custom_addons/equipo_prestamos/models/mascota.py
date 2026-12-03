from odoo import fields, models


class Mascota(models.Model):
    _name = 'equipo.mascota'
    _description = 'Mascotas de VETNico'

    nombre = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de identificación', required=True)
    tipo_mascota = fields.Selection([
        ('gato', 'Gato'),
        ('perro', 'Perro'),
        ('conejo', 'Conejo'),
        ('otro', 'Otro'),
    ], string='Tipo de mascota', required=True)
    edad = fields.Integer(string='Edad')
    estado = fields.Selection([
        ('atendido', 'Atendido'),
        ('no_atendido', 'No atendido'),
    ], string='Estado', default='no_atendido')
    