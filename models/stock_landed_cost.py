from odoo import fields, models


class StockLandedCost(models.Model):
    _inherit = "stock.landed.cost"

    # =====================================================
    # Import Information
    # =====================================================

    vessel_name = fields.Char(
        string="Vessel",
    )

    shipment_reference = fields.Char(
        string="Shipment Reference",
    )

    fx_rate = fields.Float(
        string="FX Rate",
        digits=(16, 6),
    )