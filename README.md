# Odoo 18 Learning & Docker Sandbox

Repository latihan pribadi untuk belajar pengembangan modul Odoo 18 dari nol menggunakan Docker Compose di Linux (Manjaro).

> **Catatan:** Repository ini difokuskan sebagai arsip latihan dan *boilerplate* Docker lokal, bukan modul produksi. Proyek portofolio utama dibuat di repository terpisah.

## Stack
- **Odoo:** 18.0 (`odoo:18.0`)
- **Database:** PostgreSQL 16 (`postgres:16`)
- **Environment:** Docker Compose

## Struktur Direktori
```text
.
├── .gitignore
├── README.md
├── compose.yaml
├── config/
│   └── odoo.conf.example   # Template konfigurasi Odoo
└── custom_addons/
    └── my_first_module/    # Modul latihan CRUD dasar (Latihan Pertamaku)
```

## Cara Menjalankan secara Lokal
1. Clone repository dan masuk ke folder proyek:
   ```bash
   git clone https://github.com/username-kamu/odoo-18-learning.git
   cd odoo-18-learning
   ```
2. Salin konfigurasi contoh lalu sesuaikan `admin_passwd` jika diperlukan:
   ```bash
   cp config/odoo.conf.example config/odoo.conf
   ```
3. Jalankan container:
   ```bash
   docker compose up -d
   ```
4. Buka `http://localhost:8069` dan buat database baru bernama `odoo_dev`.
5. Instal modul latihan:
   ```bash
   docker compose exec web odoo -d odoo_dev -i my_first_module --stop-after-init --no-http
   docker compose restart web
   ```

## Daftar Modul
- `my_first_module` — Aplikasi latihan pertama untuk mencatat daftar barang, harga, dan catatan.