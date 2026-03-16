from pyscript import document
import re

def sign_up(e):
    username = document.getElementById("username_input").value
    password = document.getElementById("password_input").value
    result = document.getElementById("result1")

    # Username check
    if len(username) < 7:
        result.innerHTML = "Username must be at least 7 characters."
        return

    # Password length check
    if len(password) < 10:
        result.innerHTML = "Password must be at least 10 characters."
        return

    # Password letter check
    if not re.search("[A-Za-z]", password):
        result.innerHTML = "Password must contain at least one letter."
        return

    # Password number check
    if not re.search("[0-9]", password):
        result.innerHTML = "Password must contain at least one number."
        return

    # If all conditions pass
    result.innerHTML = "<b>Account created successfully!</b>"