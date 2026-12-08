{
    'name': "equipos_prestamos",

    'summary': "Short (1 phrase/line) summary of the module's purpose",

    'description': """
Long description of module's purpose
    """,

    'author': "My Company",
    'website': "https://www.yourcompany.com",

    'category': 'Uncategorized',
    'version': '0.1',

    'depends': ['base'],

    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
        'views/equipo_views.xml',
        'views/marca_views.xml',
        'views/mascota_views.xml',
        'views/etiqueta_views.xml',
        'views/prestamo_views.xml',
        'views/veterinario_views.xml',
        'views/tratamiento_views.xml',
        'views/vacuna_views.xml',
    ],

    'demo': [
        'demo/demo.xml',
    ],
}