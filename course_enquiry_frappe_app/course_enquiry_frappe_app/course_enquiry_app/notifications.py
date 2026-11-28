import frappe
from frappe import _


def send_admin_notification(doc, method=None):
    recipient = frappe.conf.get("enquiry_admin_email")
    if not recipient:
        frappe.log_error(
            "Set enquiry_admin_email in site_config.json to receive course enquiries.",
            "Course Enquiry email recipient not configured",
        )
        return

    esc = frappe.utils.escape_html
    message = (
        "<h3>New Course Enquiry</h3>"
        f"<p><b>Name:</b> {esc(doc.full_name or '')}</p>"
        f"<p><b>Email:</b> {esc(doc.email or '')}</p>"
        f"<p><b>Phone:</b> {esc(doc.phone or '')}</p>"
        f"<p><b>Course:</b> {esc(doc.course or '')}</p>"
        f"<p><b>Qualification:</b> {esc(doc.qualification or '')}</p>"
        f"<p><b>Message:</b><br>{esc(doc.message or '')}</p>"
        f"<p><b>Enquiry ID:</b> {esc(doc.name or '')}</p>"
    )

    try:
        frappe.sendmail(
            recipients=[recipient],
            subject=_("New course enquiry: {0}").format(doc.full_name),
            message=message,
            reference_doctype=doc.doctype,
            reference_name=doc.name,
            now=True,
        )
    except Exception:
        frappe.log_error(frappe.get_traceback(), "Course Enquiry email failed")
