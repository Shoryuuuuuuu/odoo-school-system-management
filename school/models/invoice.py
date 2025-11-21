from odoo import models, fields, api

class SchoolInvoice(models.Model):
    _name = 'school.invoice'
    _description = 'Tagihan Siswa'

    name = fields.Char(string='Nomor Tagihan', required=True, default='New')
    student_id = fields.Many2one('school.student', string='Siswa', required=True)
    amount = fields.Float(string='Jumlah Tagihan', default=50000)
    date_invoice = fields.Date(string='Tanggal Tagihan', default=fields.Date.context_today)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('paid', 'Lunas')
    ], string='Status', default='draft')

    def action_paid(self):
        for rec in self:
            rec.state = 'paid'

    def action_print_receipt(self):
        return self.env.ref('school.action_report_invoice_receipt').report_action(self)