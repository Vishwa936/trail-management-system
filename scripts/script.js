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