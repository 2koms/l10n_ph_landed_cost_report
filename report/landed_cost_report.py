from odoo import api, models


class ReportLandedCost(models.AbstractModel):
    _name = "report.l10n_ph_landed_cost_report.landed_cost_report"
    _description = "Landed Cost Report"

    # =====================================================
    # Report
    # =====================================================

    @api.model
    def _get_report_values(self, docids, data=None):
        wizard = self.env["landed.cost.report.wizard"].browse(docids)

        landed_costs = self._get_landed_costs(wizard)
        rows = self._prepare_rows(landed_costs)
        totals = self._prepare_totals(rows)

        return {
            "doc_ids": wizard.ids,
            "doc_model": "landed.cost.report.wizard",
            "docs": wizard,
            "rows": rows,
            "totals": totals,
        }

    # =====================================================
    # Queries
    # =====================================================

    def _get_landed_costs(self, wizard):
        return self.env["stock.landed.cost"].search([
            ("date", ">=", wizard.date_from),
            ("date", "<=", wizard.date_to),
            ("state", "=", "done"),
        ])

    # =====================================================
    # Warehouse Breakdown
    # =====================================================

    def _get_warehouse_breakdown(self, landed_cost):
        """
        Returns the landed cost allocation per warehouse.

        Warehouse Codes
        ----------------
        TI
        SP
        SS
        OE
        FL
        PT

        The actual allocation logic will be implemented
        after identifying the valuation adjustment model.
        """

        breakdown = {
            "TI": 0.0,
            "SP": 0.0,
            "SS": 0.0,
            "OE": 0.0,
            "FL": 0.0,
            "PT": 0.0,
        }

        #
        # Future implementation
        #
        # for adjustment in landed_cost.valuation_adjustment_lines:
        #
        #     warehouse = self._get_warehouse_code(adjustment)
        #     amount = self._get_adjustment_amount(adjustment)
        #
        #     if warehouse in breakdown:
        #         breakdown[warehouse] += amount
        #

        return breakdown

    # =====================================================
    # Helpers
    # =====================================================

    def _get_warehouse_code(self, adjustment):
        """
        Returns the warehouse code for one valuation
        adjustment line.

        Future implementation.
        """
        return False

    def _get_adjustment_amount(self, adjustment):
        """
        Returns the landed cost amount allocated to one
        valuation adjustment line.

        Future implementation.
        """
        return 0.0

    # =====================================================
    # Data Preparation
    # =====================================================

    def _prepare_rows(self, landed_costs):
        rows = []

        for landed_cost in landed_costs:
            rows.append(
                self._prepare_row(landed_cost)
            )

        return rows

    def _prepare_row(self, landed_cost):

        picking = landed_cost.picking_ids[:1]

        warehouse = self._get_warehouse_breakdown(
            landed_cost
        )

        return {

            # ============================================
            # Header Information
            # ============================================

            "vessel_no": landed_cost.vessel_name,
            "rr_no": picking.name if picking else "",
            "shipment_reference": landed_cost.shipment_reference,
            "fx_rate": landed_cost.fx_rate,

            # ============================================
            # Warehouse Breakdown
            # ============================================

            "ti": warehouse["TI"],
            "sp": warehouse["SP"],
            "ss": warehouse["SS"],
            "oe": warehouse["OE"],
            "fl": warehouse["FL"],
            "pt": warehouse["PT"],

            # ============================================
            # Totals
            # ============================================

            "total_cost": landed_cost.amount_total,
            "import_vat": 0.0,
            "local_vat": 0.0,
            "total_payables": 0.0,
        }

    # =====================================================
    # Totals
    # =====================================================

    def _prepare_totals(self, rows):

        fields = (
            "ti",
            "sp",
            "ss",
            "oe",
            "fl",
            "pt",
            "total_cost",
            "import_vat",
            "local_vat",
            "total_payables",
        )

        return {
            field: sum(row[field] for row in rows)
            for field in fields
        }