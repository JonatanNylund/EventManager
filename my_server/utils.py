from flask import session
def logged_in():
    if "logged_in" in session and session["logged_in"] == True:
        return True
    else:
        return False


def is_admin():
    if "user" in session and session["user"]['role'] == "3":
        return true
    else:
        return false
