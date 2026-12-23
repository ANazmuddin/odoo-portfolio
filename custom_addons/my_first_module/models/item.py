from odoo import fields, models


class MyItem(models.Model):
    _name = 'my.item'
    _description = 'Catatan Barang Latihan'

    name = fields.Char(string='Nama Barang', required=True)
    price = fields.Float(string='Harga')
    notes = fields.Text(string='Catatan')