# 2
>>> Mascota.search([])
equipo.mascota(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11)

# 3
>>> Mascota.browse([1, 4, 7, 11, 12])
equipo.mascota(1, 4, 7, 11, 12)

# 4
>>> env['equipo.mascota']._read_group(domain=[],groupby=['codigo'],aggregates=['id:count'])
[('m-001', 1), ('m-002', 1), ('m-003', 1), ('m-004', 1), ('m-005', 1), ('m-006', 1), ('m-007', 1), ('m-008', 1), ('m-009', 1), ('m-010', 1), ('m-011', 1)]

# 5
Mascota.write(
    {'nombre':'Pepe', 'codigo':'m-007', 'tipo_mascota':'otro', 'edad':2, 'estado':'atendido',},
)
env.cr.commit()   

# 6
Mascota = env['equipo.mascota'].search([('codigo', '=', 'm-003')])
print(len(Mascota))
Mascota.write({'tipo_mascota': 'gato'})
env.cr.commit()   

# 7
Mascota = env['equipo.mascota'].browse(3)
print(f"Eliminando: {Mascota.nombre}")
Mascota.unlink() 

# 8 
Mascota = env['equipo.mascota']
Veterinario = env['equipo.veterinario']
Tratamiento = env['equipo.tratamiento']
Vacuna = env['equipo.vacuna']

# 9
mascota = Mascota.search([('codigo', '=', 'm-003')])
mascota.tratamiento_ids
mascota.vacuna_ids

# 10
mascota.veterinario_id
mascota.veterinario_id.especialidad
mascota.veterinario_id.telefono

# 11
Mascota.search([('tipo_mascota', '=', 'perro'), ('estado', '=', 'no_atendido')])
Mascota.search(['|', ('tipo_mascota', '=', 'gato'), ('tipo_mascota', '=', 'conejo')])
Mascota.search([('tipo_mascota', '!=', 'perro')])
Mascota.search([('tipo_mascota', 'in', ['perro', 'gato'])] & [('estado', '=', 'no_atendido')])

# 12
Mascota.search([], order='edad desc', limit=3)
Mascota.search([], order='nombre asc', limit=5)

# 13
Mascota.search([], order='id asc', limit=3, offset=0)
Mascota.search([], order='id asc', limit=3, offset=3)
Mascota.search([], order='id asc', limit=3, offset=6)
Mascota.search([], order='id asc', limit=3, offset=9)

# 14
Mascota.search([]).mapped(lambda m: (m.nombre, m.veterinario_id.name, m.veterinario_id.especialidad))

# 15
Mascota.search_count([])
Mascota.search_count([('estado', '=', 'atendido')])
Mascota.search_count([('estado', '=', 'no_atendido')])

# 16
Mascota._read_group([], ['tipo_mascota'], ['id:count'], groupby=['tipo_mascota'])
Mascota._read_group([], ['estado'], ['id:count'], groupby=['estado'])

# 17
Mascota._read_group([], ['edad'], ['edad:sum'])

# 18
Mascota._read_group([], ['edad'], ['edad:avg'])

# 19
Mascota._read_group([], ['edad'], ['edad:min', 'edad:max'])

# 20
Mascota._read_group([], ['tipo_mascota'], ['id:count', 'edad:avg'], groupby=['tipo_mascota'])   