document.addEventListener('DOMContentLoaded', function() {

form.addEventListener('sumbit', function (event){
    let valid = true; 

    //clear previous error
    removeError(adminComments);

    //Validate Admin Comments 
    if (adminComments.value.trim() === ''){
        showError(admincomments, "Admin Comments is required.");
        valid = false;
    }

    if (!valid){
        event.preventDefault(); //stop form submission is not valid
    }
});

//

function showError(element, message) {
    const error = document.createElement('div'); 
    error.className = 'error-message';
    error.innerText = message; 
    error.parentNode.appendChild(error);
    element.classList.add('input-errro');
}

// 

function removeError(element) {
    const error = element.parentNode.querySelector('error-message'); 
    if (error){
        error.remove();
    }
    element.classList.remove('input-error');
  }
});