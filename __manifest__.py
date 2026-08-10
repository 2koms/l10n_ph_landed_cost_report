{
    "name": "Philippines - Landed Cost Report",
    "version": "19.0.1.0.0",
    "category": "Inventory",
    "summary": "Landed Cost Summary Report",
    "description": """
Professional Landed Cost Report
================================

Features
--------
* Landed Cost Summary Report
* Warehouse Cost Breakdown
* Printable PDF
* Date Range Filtering
* Future-ready for Vessel, FX Rate and VAT
""",
    "author": "YaleTrak Philippines",
    "website": "https://yaletrak.com",
    "license": "LGPL-3",

    "depends": [
        "stock",
        "stock_landed_costs",
    ],

    "data": [
        "security/ir.model.access.csv",

        "wizard/landed_cost_report_wizard_views.xml",

        "report/landed_cost_report.xml",
        "report/landed_cost_layout.xml",
        "report/report_action.xml",

        "views/landed_cost_report_menu.xml",
    ],

    "installable": True,
    "application": False,
}