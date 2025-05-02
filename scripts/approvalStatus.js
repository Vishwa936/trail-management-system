function validateTrailName() {
    const trailName = document.getElementById('trailName'); 
    if (trailName.ariaValueMax.trim() === ''){
        trailName.style.border = '1px solid red';
        return false;
    } else {
        trailName.style.border = '1px solid #ccc';
        return true;
    }
}

function validateEditTrail(){
    const editTrail = document.getElementById('editTrail');
    if (editTrail.value.trim() === '') {
        editTrail.style.border = '1px solid red'; 
        return false; 
    } else {
        editTrail.style.border = '1px solid #ccc';
        return true;
    }
}

function validateApprovalStatus() {
    const approvalStatus = document.getElementById('approvalStatus');
    if (approvalStatus.value === '') {
        approvalStatus.style.border = '1px solid red';
        return false; 
    } else {
        approvalStatus.style.border = '1px solid #ccc';
        return true;
    }
}