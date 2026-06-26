from odoo import models, fields, api
from odoo.exceptions import ValidationError

class PatientModel(models.Model):
    _name = "clinic.patient"
    _description = "Data Pasien"
    _inherits = {'res.partner': 'partner_id'} #Delegation Inheritance

    #Fields Spesifik
    partner_id = fields.Many2one('res.partner', string='Partner', required=True, ondelete='cascade')
    blood_type = fields.Selection([
        ('a', 'A'),
        ('b', 'B'),
        ('ab', 'AB'),
        ('o', 'O')
    ], string='Golongan Darah', default='a')
    nik = fields.Char('NIK', required=True)
    date_of_birth = fields.Date('Tanggal Lahir')
    age = fields.Integer('Usia')
    appointment_count = fields.Integer(compute='_compute_appointment_count')
    appointment_ids = fields.One2many('clinic.appointment', 'patient_id', string='Appointments')

    #Method: Cek NIK
    @api.constrains('nik')
    def _check_nik(self):
        for record in self:
            if record.nik:
                cleaned_nik = record.nik.strip()
                if not cleaned_nik.isdigit():
                    raise ValidationError("NIK hanya boleh berisi angka!")
                if len(cleaned_nik) != 16:
                    raise ValidationError(f"Panjang NIK harus 16 digit!")

    #Method: Hitung Jumlah Appointment    
    @api.depends('appointment_ids')
    def _compute_appointment_count(self):
        for record in self:
            domain = [('patient_id', '=', record.id)]
            record.appointment_count = self.env['clinic.appointment'].search_count(domain)

    #Method: Action (Button "Kunjungan")
    def action_view_appointments(self):
        action = self.env['ir.actions.act_window']._for_xml_id('galerimedika_clinic.action_clinic_appointment')
        action['domain'] = [('patient_id', '=', self.id)]
        return action