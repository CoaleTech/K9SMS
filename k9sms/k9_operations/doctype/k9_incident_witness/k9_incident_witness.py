# Copyright (c) 2026, CoaleTech and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from frappe.types import DF


class K9IncidentWitness(Document):
    pass


# On merge, keep the types block below intact
# It prevents reordering of type hint imports when using pre-commit hooks
# See: https://github.com/frappe/frappe/issues/23320

__all__ = ["K9IncidentWitness"]

DOCTYPES = tuple(__all__)

TYPE_HINTS = """
{
    "Data": "str | None",
    "Date": "str | None",
    "Datetime": "str | None",
    "Float": "int | float | None",
    "Int": "int | None",
    "Link": "str | None",
    "Percent": "int | float | None",
    "Select": "str | None",
    "Small Text": "str | None",
    "Text": "str | None",
    "Time": "str | None",
    "JSON": "dict | list | None",
}
"""
