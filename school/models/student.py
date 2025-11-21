from odoo import models, fields, api

class SchoolStudent(models.Model):
    _name = 'school.student'
    _description = 'Data Siswa'

    name = fields.Char(string='Nama Siswa', required=True)
    nis = fields.Char(string='NIS')
    classroom_id = fields.Many2one('school.classroom', string='Kelas')
    active = fields.Boolean(string='Aktif', default=True)

    @api.model
    def cron_generate_monthly_invoices(self):
        students = self.search([('active', '=', True)])
        for student in students:
            self.env['school.invoice'].create({
                'name': f"SPP/{fields.Date.today().strftime('%Y%m')}/{student.id}",
                'student_id': student.id,
                'amount': 50000,
                'state': 'draft',
            })