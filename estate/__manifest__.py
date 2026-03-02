# -*- coding: utf-8 -*-
{
    'name': "Estate Property",

    'summary': "Manage real estate properties, pricing, and availability efficiently.",

    'description': """Manage real estate properties, pricing, and availability efficiently.""",
    'sequence': 1,
    'author': "Yesha",


    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Estate',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'views/estate_menu.xml',
        'views/estate_action.xml',
        'views/estate_view.xml',
        'views/estate_property_type.xml',
        'views/estate_property_offer.xml',
        'views/estate_property_tag.xml',
        'views/res_users_views.xml',
        'views/task1_views.xml',

    ],
    # only loaded in demonstration mode
    # 'demo': [
    #     'demo/demo.xml',
    # ],
    'installable': True,
    'application': True,
}

