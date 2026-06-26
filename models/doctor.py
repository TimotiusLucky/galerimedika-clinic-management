from odoo import models, fields

class DoctorModel(models.Model):
    _name = "clinic.doctor"
    _description = "Data Dokter"
    _inherits = {'res.partner': 'partner_id'} #Delegation Inheritance

    #Fields Spesifik
    partner_id = fields.Many2one('res.partner', string='Partner', required=True, ondelete='cascade')
    specialization = fields.Selection([
        ('pd', 'Spesialis Penyakit Dalam (Sp.PD)'),
        ('gigi', 'Spesialis Gigi (Sp.KG)'),
        ('anak', 'Spesialis Anak (Sp.A)'),
        ('obgin', 'Spesialis Obstetri & Ginekologi (Sp.OG)'),
        ('bedah', 'Spesialis Bedah (Sp.B)'),
        ('jantung', 'Spesialis Jantung dan Pembuluh Darah (Sp.JP)'),
        ('mata', 'Spesialis Mata (Sp.M)'),
        ('tht', 'Spesialis Telinga Hidung Tenggorokan (Sp.THT)'),
        ('kulit', 'Spesialis Kulit dan Kelamin (Sp.KK)'),
        ('saraf', 'Spesialis Saraf (Sp.S)'),
        ('radiologi', 'Spesialis Radiologi (Sp.Rad)'),
        ('anestesi', 'Spesialis Anestesiologi (Sp.An)'),
        ('psikiatri', 'Spesialis Psikiatri (Sp.KJ)'),
    ], string='Spesialisasi')
    license_number = fields.Char('Nomor Izin Praktik')