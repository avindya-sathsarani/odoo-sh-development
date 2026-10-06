{
    "name": "Odoo SH Demo",
    "version": "20.0.1.0.0",
    "category": "Tools",
    "summary": "Sample module for Odoo.sh development testing",
    "description": """
Odoo SH Demo
============
A simple module created to test the Odoo.sh development and deployment workflow.
""",
    "author": "Avindya",
    "license": "LGPL-3",
    "depends": ["base"],
    "data": [
        "security/ir.access.csv",
        "views/demo_views.xml",
         "data/demo_data.xml",
    ],
    "installable": True,
    "application": True,
}