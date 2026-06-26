{
    'name': 'Galeri Medika - Clinic Management',
    'version': '19.0.1.0.0',
    'depends': ['base', 'mail', 'account'],
    'author': 'Timotius Lucky Darmawan',
    'category': 'Administration',
    'description': """
    Galeri Medika Clinic - Sistem Pendaftaran Pasien.
    Modul kustom untuk manajemen operasional pendaftaran pasien di Galeri Medika, dibangun dengan fitur manajemen data pasien dan dokter, Pendaftaran kunjungan (appointment), Audit trail otomatis pada setiap transaksi pendaftaran, Sistem keamanan dua tingkat (Resepsionis & Koordinator Klinik).
    """,
    'data': [
        'security/res_groups.xml',
        'security/ir_rule.xml',
        'security/ir.model.access.csv',
        'views/menu.xml',
        'views/appointment_views.xml',
        'views/doctor_views.xml',
        'views/patient_views.xml',
        'demo/demo_data.xml',
    ],
    'application': True,
    'installable': True,
    'auto_install': False,
    'license': 'LGPL-3'
}