// function for checking input value for only alphanumeric, spaces and hypens
function checkAlphanumericEtc(field) {
    var user_input = field.value;
    var error_msg = document.querySelector(`.error-msg[data-for='${field.name}']`);

    // regular expression to allow only alphanumeric, spaces and hypens
    var alphanum_regExp = /^[a-zA-Z0-9\s-]+$/; // personalised version of https://www.regexlib.com/REDetails.aspx?regexp_id=12

    if (alphanum_regExp.test(user_input) || user_input.length == 0) {
        error_msg.innerHTML = "";
        field.style.border = "none";
    }
    else {
        error_msg.innerHTML = "Only letters, numbers, spaces, and hyphens are allowed";
        field.style.border = "1px solid red";
    }
}

// checkFloatNumber-function
// function to check if user input is float and positive
function checkFloatNumber(field) {
    var user_input = field.value;
    var error_msg = document.querySelector(`.error-msg[data-for='${field.name}']`);

    if (!isNaN(Number(user_input)) && user_input >= 0 || user_input.length == 0) {
        error_msg.innerHTML = "";
        field.style.border = "none";
    }
    else {
        error_msg.innerHTML = "Only positive numbers/decimals are allowed";
    }
}

// function for checking input value for [-90 to 90] format
function checkLatLongFormat(field) {
    var user_input = field.value.trim();
    var error_msg = document.querySelector(`.error-msg[data-for='${field.name}']`);

    if (user_input.includes(",")) {
      const input_values = user_input.split(",");
      var lat = input_values[0];
      var long = input_values[1];

      if (input_values.length == 2 && !isNaN(Number(lat)) && !isNaN(Number(long))) {
        if (lat <= 90 && lat >= -90 && long <= 180 && long >= -180) {
          error_msg.innerHTML = "";
          field.style.border = "none";
        } else {
          error_msg.innerHTML = "Please enter the latitude in the range [-90 to 90] and longitude in the range [-180 to 180]."
          field.style.border = "1px solid red";
        }
      } else {
        error_msg.innerHTML = "Please enter the GPS Coordinates in the format [latitude, longitude]."
        field.style.border = "1px solid red";
      } 
    } else if (user_input.length == 0) {
      error_msg.innerHTML = "";
      field.style.border = "none";
    }  else {
        error_msg.innerHTML = "Please enter the GPS Coordinates in the format [latitude, longitude]."
        field.style.border = "1px solid red";
    }
}

//function to validate time
function validateTime(obj,msg) {
    var val = obj.value;
    if(val==0){
        msg.innerHTML = "Estimated time must be greater than 0"
    } else if (val<0) {
        msg.innerHTML = "Estimated time must be a positive number..";
    }
    else
        msg.innerHTML = "";
    
    return;
  }

  // function to validate selection from selection fields
  function validateSelect(field) {
    var user_input = field.value;
    var error = document.querySelector(`.error-msg[data-for='${field.name}']`);
  
    if (user_input === "") {
      error.innerHTML = "Please select an option.";
      field.style.border = "1px solid red";
    } else {
      error.innerHTML = "";
      field.style.border = "none";
    }
  }

  //function to validate user notes, parrameters like obj and msg can be added for code reusability
  function validateNotes(obj, msg) {
  
    var notes = obj.value;
    var regExpression = /^[A-Za-z0-9\s.,-]+$/; // Learned from Youtube https://youtu.be/9RksQ5YT7FM?si=YwiTByuPgsyt7f6w, so that it  contain any alphanumeric(A-z or a-z), space(\s), full stop(.), comma(,), and hyphen(-)
  
    if (notes !== "" && !regExpression.test(notes)) {
      msg.innerHTML = "Only letters, numbers, spaces, periods, commas, and hyphens are allowed.";
      return false;
    } else {
      msg.innerHTML = "";
      return true;
    }
  }
  
  function validateForm(theForm){
    var valid = true;            //assume the form is valid to start with
    for (var i = 0; i < theForm.length; i++) {

        if(theForm[i].attributes["required"]) {
    
          if(theForm[i].value == "") {
            valid = false;
            theForm[i].style.border = '1px solid #ff0000';
          } else {
            theForm[i].style.border = '1px solid #ccc';
          }
          if(theForm[i].type == "radio") {
            radiosContainer = document.querySelector(".radios");
            if(theForm[theForm[i].name].value == "") {
              valid = false;
              radiosContainer.style.color = "red";
            } else {
              radiosContainer.style.color = "black";
            }
          }
    
        }
        
      }
      return valid;

}

// function for validate email
function validateEmail() {
  const emailInput = document.getElementById("email");
  const email = emailInput.value.trim();
  const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  const emailError = document.getElementById("emailError");

  if (!emailPattern.test(email)) {
    emailError.textContent = "Please enter a valid email address.";
    emailInput.style.border = "1px solid red";
  } else {
    emailError.textContent = "";
    emailInput.style.border = "none";
  }
}

// function for validate password
function validatePassword() {
  const passwordInput = document.getElementById("password");
  const password = passwordInput.value;
  const passwordPattern = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[!@#$%^()\-\[\]])[A-Za-z\d!@#$%^()\-\[\]\S]{10,}$/;
  const passwordError = document.getElementById("passwordError");

  if (!passwordPattern.test(password)) {
    passwordError.textContent = "Password must be at least 10 characters, include uppercase, lowercase, number, special character (!@#$%^()-), and contain no spaces.";
    passwordInput.style.border = "1px solid red";
  } else {
    passwordError.textContent = "";
    passwordInput.style.border = "none";
  }
}

// function for validate confirm password
function validateConfirmPassword() {
  const confirmPasswordInput = document.getElementById("confirmPassword");
  const passwordInput = document.getElementById("password");
  const password = passwordInput.value;
  const confirmPassword = confirmPasswordInput.value;
  const confirmPasswordError = document.getElementById("confirmPasswordError");

  if (password !== confirmPassword) {
    confirmPasswordError.textContent = "The Password must match.";
    confirmPasswordInput.style.border = "1px solid red";
  } else {
    confirmPasswordError.textContent = "";
    confirmPasswordInput.style.border = "none";
  }
}