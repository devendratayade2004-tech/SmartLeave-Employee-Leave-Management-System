// SmartLeave Frontend Logic
document.addEventListener('DOMContentLoaded', function() {
    // Auto-dismiss alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // Example: Form validation enhancement
    const leaveForm = document.querySelector('form');
    if (leaveForm) {
        leaveForm.addEventListener('submit', function(e) {
            const startDateEl = document.getElementById('id_start_date');
            const endDateEl = document.getElementById('id_end_date');

            if (startDateEl && endDateEl) {
                const startDate = new Date(startDateEl.value);
                const endDate = new Date(endDateEl.value);

                if (endDate < startDate) {
                    e.preventDefault();
                    alert('End date cannot be before start date!');
                }
            }
        });
    }
});
