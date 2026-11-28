frappe.ready(function () {
    const phoneSelector = '[data-fieldname="phone"]';
    const qualificationSelector = '[data-fieldname="qualification"]';
    const messageSelector = '[data-fieldname="message"]';
    const courseSelector = '[data-fieldname="course"]';

    function inputWithin(selector) {
        return document.querySelector(selector + " input, " + selector + " select, " + selector + " textarea");
    }

    const phone = inputWithin(phoneSelector);
    if (phone) {
        phone.setAttribute("inputmode", "numeric");
        phone.setAttribute("maxlength", "10");
        phone.addEventListener("input", function () {
            this.value = this.value.replace(/\D/g, "").slice(0, 10);
        });
    }

    function updateMessageVisibility() {
        const qualification = inputWithin(qualificationSelector);
        const wrapper = document.querySelector(messageSelector);
        if (!wrapper || !qualification) return;

        // Message is shown for Diploma, Undergraduate, Graduate, Postgraduate and Other.
        const show = ["Diploma", "Undergraduate", "Graduate", "Postgraduate", "Other"]
            .includes(qualification.value);
        wrapper.style.display = show ? "" : "none";
        if (!show) {
            const message = inputWithin(messageSelector);
            if (message) message.value = "";
        }
    }

    const qualification = inputWithin(qualificationSelector);
    if (qualification) {
        qualification.addEventListener("change", updateMessageVisibility);
        updateMessageVisibility();
    }

    const courseFromUrl = new URLSearchParams(window.location.search).get("course");
    const course = inputWithin(courseSelector);
    if (courseFromUrl && course && !course.value) {
        course.value = courseFromUrl;
        course.dispatchEvent(new Event("input", { bubbles: true }));
        course.dispatchEvent(new Event("change", { bubbles: true }));
    }

    const form = document.querySelector("form.web-form");
    if (form) {
        form.addEventListener("submit", function (event) {
            const value = phone ? phone.value.trim() : "";
            if (!/^\d{10}$/.test(value)) {
                event.preventDefault();
                frappe.msgprint(__("Please enter a valid 10-digit phone number."));
                if (phone) phone.focus();
            }
        }, true);
    }
});
