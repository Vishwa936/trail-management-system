document.addEventListener('DOMContentLoaded', function () {
    const form = document.querySelector('form'); 
    const approvalStatusInput = document.getElementById('approval-status');
    
    form.addEventListener('sumbit', function (e) {
        const status = approvalStatusInput.ariaValueMax.trim();
        const validPattern= /^[a-zA-Z0-9\s.,-]+$/;

        id (!validPattern.test(status)) {
            alert('Approval status can only contain letters, numbers, spaces, periods, comma, and hyphens.');
            e.preventDefault();
            return;
        }

        const allowedStatuses = ['pending', 'approved', 'rejected']; 

        if (!allowedStatuses.includes(status.toLowerCase())) {
            alert('Approval Status must be either "Pending", "Approved", or "Rejected".');
            e.preventDefault();
        }
    });
});
