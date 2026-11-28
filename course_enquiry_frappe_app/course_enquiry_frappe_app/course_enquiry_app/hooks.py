app_name = "course_enquiry_app"
app_title = "Course Enquiry"
app_publisher = "Your Organization"
app_description = "Public course enquiry form"
app_email = "admin@example.com"
app_license = "MIT"

doc_events = {
    "Course Enquiry": {
        "after_insert": "course_enquiry_app.notifications.send_admin_notification"
    }
}
