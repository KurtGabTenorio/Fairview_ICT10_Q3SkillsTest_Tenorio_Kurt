from pyscript import document

def validate_account(event):
    username = document.getElementById("username").value
    password = document.getElementById("password").value
    errorDiv = document.getElementById("error")
    successDiv = document.getElementById("success")

    # clear previous messages
    errorDiv.innerText = ""
    successDiv.innerText = ""

    errors = []

    # Username check
    if len(username) < 7:
        errors.append("Username must be at least 7 characters long.")

    # Password length check
    if len(password) < 10:
        errors.append("Password must be at least 10 characters long.")

    # Password must contain at least one letter
    has_letter = any(char.isalpha() for char in password)
    if not has_letter:
        errors.append("Password must contain at least one letter.")

    # Password must contain at least one number
    has_number = any(char.isdigit() for char in password)
    if not has_number:
        errors.append("Password must contain at least one number.")

    # Show results
    if errors:
        errorDiv.innerText = "\n".join(errors)
    else:
        successDiv.innerText = "Account created successfully!"