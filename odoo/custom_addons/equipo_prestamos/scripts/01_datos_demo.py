# -*- coding: utf-8 -*-

Mascota = env['equipo.mascota']

MASCOTAS = [
    {'nombre':'Pepe', 'codigo':'m-007', 'tipo_mascota':'otro', 'edad':2, 'estado':'atendido',},
    {'nombre':'Jeronimo', 'codigo':'m-008', 'tipo_mascota':'perro', 'edad':5, 'estado':'atendido',},
    {'nombre':'Isma', 'codigo':'m-009', 'tipo_mascota':'otro', 'edad':3, 'estado':'atendido',},
    {'nombre':'Gome', 'codigo':'m-010', 'tipo_mascota':'conejo', 'edad':1, 'estado':'no_atendido',},
    {'nombre':'Juancho', 'codigo':'m-011', 'tipo_mascota':'perro', 'edad':4, 'estado':'atendido',},
]

creados=0

for mascota in MASCOTAS:
    if Mascota.search_count([('codigo', '=', mascota['codigo'])]):
        print(f"{mascota['codigo']} ya existe, revisa el id")
        continue

    Mascota.create(mascota)
    creados+=1
    print(f"{mascota['codigo']} creado")

env.cr.commit()

total=Mascota.search_count([])
print(f'\n{creados} mascotas ingresadas correctamente. Total en la base de datos {total}')



Veterinaio = env['equipo.veterinario']

VETERINARIOS = [
    {'name':'Juan Carlos Ramirez', 'especialidad':'Dr. Anestesiologo', 'telefono':'0991654558',},
    {'name':'Gabriel de la Torre', 'especialidad':'Dr. Cirujano', 'telefono':'095215487',},
    {'name':'Saray Fonseca', 'especialidad':'Dr. Traumatologia', 'telefono':'0995224157',},
    {'name':'David Tipán', 'especialidad':'Dr. Medico General', 'telefono':'0974122584',},
    {'name':'Andrea Arteaga', 'especialidad':'Dr. Medicina Legal', 'telefono':'0959491558',},
]

creados=0

for veterinario in VETERINARIOS:
    if Veterinario.search_count([('name', '=', veterinario['name'])]):
        print(f"{veterinario['name']} ya existe el Doctor, revisa el nombre")
        continue

    Veterinario.create(veterinario)
    creados+=1
    print(f"{veterinario['name']} creado")

env.cr.commit()

total=Veterinario.search_count([])
print(f'\n{creados} Veterianrios ingresadas correctamente. Total en la base de datos {total}')