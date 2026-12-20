# -*- coding: utf-8 -*-
{
    'name': "Hospital Manager",
    'summary': "Product for hospitals and patients",
    'description': """
          using this module for complete manage your hospital and get good reports 
    """,
    'author': "Abdullah Essa",
    'website': "https://www.linkedin.com/in/abdullah-essa-224750450/",
    'category': 'Uncategorized',
    'version': '0.1.1',

    'depends': [
        'base',
        'mail',
        'stock',
        'product',
        'sale',
        'purchase',
        'account',
        'point_of_sale',
        'crm',
        'hr',
    ],

    'assets': {
        'web.assets_backend': [
            'my_hospital/static/src/scss/rtl.scss',
        ],
    },

    'data': [
    'security/ir.model.access.csv',
    'security/security.xml',
    'data/sequences.xml',

    'views/employee_view.xml',
    'views/doctors.xml',
    'wizards/add_appointment.xml',
    'views/patients.xml',
    'views/appointments.xml',
    'views/prescription_views.xml',
    'views/product_template_views.xml',

    'reports/appointment_report_templates.xml',
    'reports/appointment_report_action.xml',

    'views/menus.xml',
],
}