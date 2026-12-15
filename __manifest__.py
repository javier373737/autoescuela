# -*- coding: utf-8 -*-
{
    'name': "autoescuela",

    'summary': "Gestion de la autoescuela de clases",

    'description': """
Esto es un modulo de pruebas que trata acerca de como construir un modulo en Odoo17
    """,

    'author': "Javier",
    'website': "https://site.educa.madrid.org/ies.alonsodeavellan.alcala/",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Coches',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
    'application': True,
}
#Comentario de prueba
