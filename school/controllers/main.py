from odoo import http
from odoo.http import request
import json

class SchoolController(http.Controller):
    @http.route('/api/teachers', type='http', auth='public', methods=['GET'], csrf=False)
    def get_teachers(self, **kw):
        teachers = request.env['school.teacher'].sudo().search([])
        data_guru = []
        for teacher in teachers:
            data_guru.append({
                'id': teacher.id,
                'name': teacher.name,
                'address': teacher.address,
                'phone': teacher.phone,
                'jumlah_siswa': teacher.student_count
            })
        return request.make_response(json.dumps({'status': 'success', 'data': data_guru}), [('Content-Type', 'application/json')])
    @http.route('/api/student/create', type='http', auth='public', methods=['POST'], csrf=False)
    def create_student(self, **post):
        try:
            nama_siswa = post.get('name')
            if not nama_siswa:
                return request.make_response(json.dumps({'status': 'error', 'message': 'Nama siswa wajib diisi'}), [('Content-Type', 'application/json')])
            new_student = request.env['school.student'].sudo().create({
                'name': nama_siswa,
                'nis': post.get('nis'),
                'classroom_id': int(post.get('classroom_id')) if post.get('classroom_id') else False
            })

            return request.make_response(json.dumps({'status': 'success', 'message': 'Siswa berhasil ditambahkan', 'id': new_student.id, 'name': new_student.name}), [('Content-Type', 'application/json')])
        except Exception as e:
            return request.make_response(json.dumps({'status': 'error',
                                                     'message': str(e)}), [('Content-Type', 'application/json')])