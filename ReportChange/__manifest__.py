
{
    'name': 'Reports Change',
    'version': '1.0',
    'category': 'Accounting',
    'summary': 'Safely customize Invoice PDF totals and payments section',
    'depends': ['account'],
    'data': [
        'views/invoice_report_inherit.xml',
        'views/report_payment_receipt.xml'
    ],
    'installable': True,
    'application': False,
}
