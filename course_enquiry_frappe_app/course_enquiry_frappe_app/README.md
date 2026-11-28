# Course Enquiry — Frappe custom app

Creates a public Course Enquiry Web Form at `/course-enquiry`, with client/server
validation, duplicate prevention, custom styling, and an admin email notification.

## Install in your bench

From `~/my-bench` (or your bench directory):

```bash
bench new-app course_enquiry_app
```

Complete the prompts, then copy the `course_enquiry_app` folder from this ZIP into
`apps/course_enquiry_app/` (merge/replace the generated package files). The ZIP's
top-level `course_enquiry_app/` folder is the Python app package.

```bash
bench --site your-site-name install-app course_enquiry_app
bench --site your-site-name migrate
bench build
bench restart
```

If the app is already installed, skip `install-app` after updating the files.

## Admin email

Configure the recipient:

```bash
bench --site your-site-name set-config enquiry_admin_email admin@example.com
```

Configure an outgoing Email Account / SMTP in Frappe. The form submission is
saved even if email delivery fails; the failure is recorded in Error Log.

## Test

- Open `https://your-domain.com/course-enquiry` in a private browser window.
- Submit a valid 10-digit phone number; confirm the success message and record.
- Try a 9- or 11-digit number; client validation blocks it.
- Submit the same email + course again; server validation rejects the duplicate.
- Open `/course-enquiry?course=Drone`; Course should prefill as Drone.
- Check the configured admin inbox.

The actual hosted URL and email delivery require deployment on your Frappe site
and working SMTP credentials. Public forms should be protected with CAPTCHA or
rate limiting before production use.
