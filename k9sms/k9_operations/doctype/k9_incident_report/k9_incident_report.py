# Copyright (c) 2026, CoaleTech and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from frappe.types import DF


class K9IncidentReport(Document):
    def validate(self):
        """Validate incident report before saving"""
        # Ensure incident date is not in the future
        if self.incident_date and self.incident_date > frappe.utils.today():
            frappe.throw(_("Incident Date cannot be in the future"))

    def on_submit(self):
        """Actions when incident report is submitted"""
        # Send notification to Unit Commander and Legal if required
        self.send_workflow_notifications()

    def send_workflow_notifications(self):
        """Send notifications based on incident type and workflow state"""
        from frappe.desk.doctype.notification.notification import get_notification_config

        # Critical incident types that need immediate notification
        critical_incidents = ["Use of Force", "Bite Incident", "K9 Injury", "K9 Death"]

        if self.incident_type in critical_incidents:
            # Notify Unit Commander and Legal
            recipients = self.get_critical_incident_recipients()
            if recipients:
                self.send_notification(recipients)

    def get_critical_incident_recipients(self):
        """Get users to notify for critical incidents"""
        recipients = []

        # Get users with K9 Unit Commander role
        commander_users = frappe.get_all("Has Role", {
            "role": "K9 Unit Commander",
            "parenttype": "User"
        }, pluck="parent")

        # Get users with K9 Legal role
        legal_users = frappe.get_all("Has Role", {
            "role": "K9 Legal",
            "parenttype": "User"
        }, pluck="parent")

        recipients.extend(commander_users)
        recipients.extend(legal_users)

        return list(set(recipients))

    def send_notification(self, recipients):
        """Send notification to recipients"""
        from frappe.share import add

        subject = f"Critical Incident Report: {self.name} - {self.incident_type}"
        message = f"""
        A critical incident report has been submitted:

        K9: {self.k9_profile}
        Incident Type: {self.incident_type}
        Date: {self.incident_date}
        Location: {self.location}

        Please review the incident report for details.
        """

        for recipient in recipients:
            # Add the document to the recipient's workspace
            add(
                doctype=self.doctype,
                name=self.name,
                user=recipient,
                read=1,
                write=1,
                share=0
            )

            # Send notification
            frappe.sendmail(
                recipients=[recipient],
                subject=subject,
                message=message,
                reference_doctype=self.doctype,
                reference_name=self.name
            )


# On merge, keep the types block below intact
# It prevents reordering of type hint imports when using pre-commit hooks
# See: https://github.com/frappe/frappe/issues/23320

__all__ = ["K9IncidentReport"]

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
