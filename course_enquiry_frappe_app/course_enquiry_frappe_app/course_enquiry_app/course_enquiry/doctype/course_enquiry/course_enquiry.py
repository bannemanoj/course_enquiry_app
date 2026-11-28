import frappe
from frappe.model.document import Document
from frappe import _


class CourseEnquiry(Document):
    def validate(self):
        self.validate_phone()
        self.validate_duplicate()

    def validate_phone(self):
        phone = (self.phone or "").strip()
        if not phone.isdigit() or len(phone) != 10:
            frappe.throw(_("Phone number must contain exactly 10 digits."))

    def validate_duplicate(self):
        if not self.email or not self.course:
            return

        duplicate = frappe.db.sql(
            "SELECT name FROM `tabCourse Enquiry` "
            "WHERE lower(email) = lower(%s) "
            "AND lower(course) = lower(%s) "
            "AND name != %s LIMIT 1",
            (self.email.strip(), self.course.strip(), self.name or ""),
            as_dict=True,
        )
        if duplicate:
            frappe.throw(
                _("An enquiry with this email address and course already exists.")
            )
