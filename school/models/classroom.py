from odoo import models, fields

class SchoolClassroom(models.Model):
    _name = 'school.classroom'
    _description = 'Kelas Sekolah'

    name = fields.Char(string='Nama Kelas', required=True)
    teacher_id = fields.Many2one('school.teacher', string='Wali Kelas')
    student_id = fields.One2many('school.student', 'classroom_id', string='Siswa')