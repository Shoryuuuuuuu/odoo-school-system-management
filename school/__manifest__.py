{
    'name': 'School Management System',
    'version': '1.0',
    'summary': 'Manage school operations including students, teachers, and classes',
    'description': 'Latihan module Odoo untuk manajemen sekolah',
    'author': 'Rivaldi',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'data/cron.xml',
        'data/paper_format.xml',
        'views/teacher_view.xml',
        'views/classroom_view.xml',
        'views/student_view.xml',
        'views/invoice_view.xml',
        'reports/teacher_report.xml',
        'reports/invoice_report.xml',
        
        
    ],
    'installable': True,
    'application': True,
}