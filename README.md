# Galeri Medika - Clinic Management
Modul Odoo 19 untuk manajemen operasional pendaftaran pasien di Galeri Medika.

## Fitur Utama
- Manajemen data pasien dan dokter.
- Pendaftaran kunjungan (appointment) pasien dengan alur status: Draft → Confirmed → In Progress → Done / Cancelled.
- Pencegahan bentrokan jadwal dokter pada waktu yang sama.
- Tampilan Kanban, Tree, Calendar, dan Form yang informatif.
- Integrasi Chatter (mail.thread) dan Activities (mail.activity.mixin).
- Sistem keamanan dua tingkat: Resepsionis (CRU appointment & pasien) dan Koordinator Klinik (full CRUD).
- Data demo siap pakai (2 dokter, 3 pasien, 5 appointment).

## Instalasi
1. Letakkan folder `galerimedika_clinic` di direktori addons Odoo.
2. Restart server Odoo.
3. Aktifkan Developer Mode, buka Apps > Update Apps List.
4. Cari "Galeri Medika" (tanpa filter/grup) dan klik "Activate".

## Hak Akses
- Semua pengguna yang tidak memiliki hak akses sebagai Resepsionis atau Koordinator hanya dapat melihat (read-only) data pasien, dokter, dan appointment tanpa perlu melakukan pengaturan tambahan.
- Untuk membuat, mengedit, atau menghapus data, pengguna harus melakukan pengaturan tambahan untuk mendapatkan hak akses sebagai Resepsionis atau Koordinator Klinik oleh Administrator melalui menu Settings > Users & Companies > Users.

## Lisensi
LGPL-3