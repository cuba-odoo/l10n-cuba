from lxml import etree

from odoo import SUPERUSER_ID, api
from odoo.tools import file_open


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    for report in ("es", "er", "ege", "evab", "5927_00"):
        filename = f"l10n_cu_reports/data/account_financial_report_{report}.xml"
        with file_open(filename, "rb") as source:
            tree = etree.parse(source)
        for field in tree.xpath("//field[@name='account_code_domain']"):
            xmlid = field.getparent().get("id")
            line = env.ref(f"l10n_cu_reports.{xmlid}", raise_if_not_found=False)
            if line and not line.account_code_domain:
                line.account_code_domain = field.text.strip()
