// function for Trail Name validation
function checkTrailName() {
    var user_input = document.forms[0].trail_name.value;
    var trail_name_input = document.getElementById("trail_name");
    var error_msg = document.getElementById("trail_name-error");

    // regular expression to allow only alphanumeric, spaces and hypens
    var alphanum_regExp = /^[a-zA-Z0-9\s-]+$/; // personalised version of https://www.regexlib.com/REDetails.aspx?regexp_id=12
    
    if (alphanum_regExp.test(user_input) || user_input.length == 0) {
        error_msg.innerHTML = "";
        trail_name_input.style.border = "none";
    }
    else {
        error_msg.innerHTML = "Trail name can only include letters, numbers, spaces, and hyphens.";
        trail_name_input.style.border = "1px solid red";
    }
}

// function for Trail Location validation
function checkTrailLocation() {
    var user_input = document.forms[0].location.value;
    var location_input = document.getElementById("location");
    var error_msg = document.getElementById("location-error");

    // regular expression to allow only alphanumeric, spaces and hypens
    var alphanum_regExp = /^[a-zA-Z0-9\s-]+$/; // personalised version of https://www.regexlib.com/REDetails.aspx?regexp_id=12
    
    if (alphanum_regExp.test(user_input) || user_input.length == 0) {
        error_msg.innerHTML = "";
        location_input.style.border = "none";
    }
    else {
        error_msg.innerHTML = "Location can only include letters, numbers, spaces, and hyphens.";
        location_input.style.border = "1px solid red";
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

  // function to validate trail type
  function validateTrailType() {
    var trailType = document.getElementById('trail_type');
    var error = document.getElementById('trailTypeError');
  
    if (trailType.value === "") {
      error.innerHTML = "Please select a trail type.";
     
    } else {
      error.innerHTML = "";

    }
    return;
  }

  //function to validate user notes, parrameters like obj and msg can be added for code reusability
  function validateUserNotes() {
    var notes = document.getElementById('notes').value.trim();
    var error = document.getElementById('noteError');
    var regExpression = /^[A-Za-z0-9\s.,-]+$/; // Learned from Youtube https://youtu.be/9RksQ5YT7FM?si=YwiTByuPgsyt7f6w, so that it  contain any alphanumeric(A-z or a-z), space(\s), full stop(.), comma(,), and hyphen(-)
  
    if (notes !== "" && !regExpression.test(notes)) {
      error.innerHTML = "Only letters, numbers, spaces, periods, commas, and hyphens are allowed.";
      return false;
    } else {
      error.innerHTML = "";
      return true;
    }
  }
  
  
  
