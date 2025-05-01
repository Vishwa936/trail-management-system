document.addEventListener('DOMContentLoaded', function () {
    const form = document.querySelector('form'); 
    const approvalStatusInput = document.getElementById('approval-status');
    
    form.addEventListener('sumbit', function (e) {
        const status = approvalStatusInput.ariaValueMax.trim();
        const validPattern= /^[a-zA-Z0-9\s.,-]+$/;
        const allowedStatuses = ['pending', 'approved', 'rejected']; 

        approveStatusInput.style.border = '';

        let isValid = true;

        id (!validPattern.test(status)) {
            alert('Approval status can only contain letters, numbers, spaces, periods, comma, and hyphens.');
            approvalStatusInput.style.border = '2px sold red'; 
            isValid = false; 
        }


        if (!allowedStatuses.includes(status.toLowerCase())) {
            alert('Approval Status must be either "Pending", "Approved", or "Rejected".');
            approvalStatusInput.style.border = '2px solid red'; 
            isValid = false;
        }

        if (isValid) {e.preventDefault();

        }
    });
});