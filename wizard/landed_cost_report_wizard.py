from odoo import api, fields, models
from odoo.exceptions import ValidationError


class LandedCostReportWizard(models.TransientModel):
    _name = "landed.cost.report.wizard"
    _description = "Landed Cost Report Wizard"

    date_from = fields.Date(
        string="Date From",
        required=True,
        default=fields.Date.context_today,
    )

    date_to = fields.Date(
        string="Date To",
        required=True,
        default=fields.Date.context_today,
    )

    company_id = fields.Many2one(
        "res.company",
        string="Company",
        default=lambda self: self.env.company,
        required=True,
    )

    @api.constrains("date_from", "date_to")
    def _check_date_range(self):
        for rec in self:
            if rec.date_from and rec.date_to and rec.date_from > rec.date_to:
                raise ValidationError(
                    "Date From cannot be later than Date To."
                )

    def action_print_report(self):
        return self.env.ref(
            "l10n_ph_landed_cost_report.action_report_landed_cost"
        ).report_action(self)