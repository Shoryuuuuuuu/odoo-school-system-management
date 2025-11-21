from odoo import models, fields, api
from odoo.exceptions import ValidationError

class SchoolTeacher(models.Model):
    _name = 'school.teacher'
    _description = 'Data Guru'

    name = fields.Char(string='Nama Guru', required=True)
    address = fields.Text(string='Alamat')
    phone = fields.Char(string='Nomor Telepon')

    classroom_ids = fields.One2many('school.classroom', 'teacher_id', string='Kelas ajar')

    student_count = fields.Integer(string='Jumlah Siswa', compute='_compute_student_count')

    @api.depends('classroom_ids.student_id')
    def _compute_student_count(self):
        for teacher in self:
            total_students = 0
            for classroom in teacher.classroom_ids:
                total_students += len(classroom.student_id)
            teacher.student_count = total_students
    
    def action_toggle_students(self):
        for teacher in self:
            classroom_ids = teacher.classroom_ids.ids
            all_students = self.env['school.student'].with_context(active_test=False).search([('classroom_id', 'in', classroom_ids)])
            for student in all_students:
                student.active = not student.active
    @api.constrains('phone')
    def _check_phone_unique(self):
        for teacher in self:
            duplicate = self.search([('phone', '=', teacher.phone), ('id', '!=', teacher.id)])
            if duplicate:
                raise ValidationError("Nomor telepon harus unik untuk setiap guru.")
