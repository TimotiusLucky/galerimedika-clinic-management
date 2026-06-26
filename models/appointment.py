from odoo import models, fields, api
from odoo.exceptions import ValidationError

class AppointmentModel(models.Model):
    _name = "clinic.appointment"
    _description = "Data Pendaftaran & Reservasi"
    _order = 'appointment_datetime desc'
    _inherit = ['mail.thread', 'mail.activity.mixin'] #Inheritance
    
    #Fields Spesifik
    patient_id = fields.Many2one('clinic.patient', string='Pasien', required=True, ondelete='cascade')
    doctor_id = fields.Many2one('clinic.doctor', string='Dokter', required=True, ondelete='cascade')
    appointment_datetime = fields.Datetime('Waktu Kunjungan', required=True)
    complaint = fields.Text('Keluhan')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled')
    ], string='Status', default='draft', tracking=True)
    
    #Method: Cek Appointment
    @api.constrains('doctor_id', 'appointment_datetime', 'state')
    def _check_appointment_conflict(self):
        for record in self:
            if record.state == 'confirmed':
                domain = [('doctor_id', '=', record.doctor_id.id), ('appointment_datetime', '=', record.appointment_datetime), ('state', '=', 'confirmed'), ('id', '!=', record.id)]
                conflict_count = self.env['clinic.appointment'].search_count(domain)

                if conflict_count>0:
                    raise ValidationError(f"Ubah waktu kunjungan, {record.doctor_id.name} sudah memiliki janji!")

    #Method: Chatter & Activities
    @api.model_create_multi
    def create(self, vals_list):
        self = self.with_context(tracking_disable=True)
        appointments = super().create(vals_list)
        for appointment in appointments:
            appointment.message_post(
                subject="Pembuatan Appointment Baru",
                body=f"Appointment untuk {appointment.patient_id.name} dengan {appointment.doctor_id.name} pada {appointment.appointment_datetime}",
                subtype_xmlid='mail.mt_note'
            )
        return appointments
    def _creation_subtype(self):
        return False

    #Method: Action (Update State)
    def action_confirm(self):
        self = self.with_context(tracking_disable=True)
        for rec in self:
            rec.state = 'confirmed'
            rec.message_post(
                subject=f"{self.env.user.name} melakukan konfirmasi appointment",
                body=f"Appointment telah dikonfirmasi oleh {self.env.user.name}."
            )
    def action_in_progress(self):
        self = self.with_context(tracking_disable=True)
        for rec in self:
            rec.state = 'in_progress'
            rec.message_post(
                subject=f"{self.env.user.name} melakukan pemeriksaan",
                body=f"Appointment telah perbarui statusnya menjadi pemeriksaan oleh {self.env.user.name}."
            )
    def action_done(self):
        self = self.with_context(tracking_disable=True)
        for rec in self:
            rec.state = 'done'
            rec.message_post(
                subject=f"{self.env.user.name} menyelesaikan appointment",
                body=f"Appointment telah diselesaikan oleh {self.env.user.name}."
            )
    def action_cancel(self):
        self = self.with_context(tracking_disable=True)
        for rec in self:
            rec.state = 'cancelled'
            rec.message_post(
                subject=f"{self.env.user.name} melakukan konfirmasi appointment",
                body=f"Appointment dibatalkan oleh {self.env.user.name}."
            )