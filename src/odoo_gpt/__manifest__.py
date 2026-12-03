# -*- coding: utf-8 -*-
{
    'name': "OpenAI GPT 文字回應",

    'summary': """
        透過網址參數呼叫 OpenAI API，並在網頁輸出模型回應""",

    'description': """
        於 /extraaddons/?prompt=問題 呼叫 OpenAI Completions API，將回應以文字輸出。
    """,

    'author': "My Company",
    'website': "http://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/12.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',
    'license': 'GPL-3',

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
}