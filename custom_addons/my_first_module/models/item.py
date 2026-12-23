from odoo import api, fields, models


class MyItem(models.Model):
    _name = 'my.item'
    _description = 'Catatan Barang Latihan'

    name = fields.Char(string='Nama Barang', required=True)
    price = fields.Float(string='Harga')
    qty = fields.Integer(string='Stok', default=1)
    total_value = fields.Float(
        string='Total Nilai',
        compute='_compute_total_value',
        store=True,
    )
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('active', 'Aktif'),
        ],
        string='Status',
        default='draft',
    )
    notes = fields.Text(string='Catatan')

    @api.depends('price', 'qty')
    def _compute_total_value(self):
        for rec in self:
            rec.total_value = rec.price * rec.qty

    def action_confirm(self):
        for rec in self:
            rec.state = 'active'

    def action_reset_draft(self):
        for rec in self:
            rec.state = 'draft'