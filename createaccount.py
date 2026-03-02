from pyscript import document, display

def account_creation(e): #we put e for event handling
    document.getElementById("output").innerHTML = ""
    username = document.getElementById("Username").value
    password = document.getElementById("Password").value

    #username length
    if len(username) < 7:
        display("Your username must be at least 7 characters long.", target="output")
        return

    #password length
    if len(password) < 10:
        display("Your password must be at least 10 characters long.", target="output")
        return

    #to check if the password has letter and number
    has_letter = False
    has_number = False

    for character in password:
        if character.isalpha():
            has_letter = True
        if character.isdigit():
            has_number = True

    if not has_letter:
        display("Password must contain at least one letter.", target="output")
        return

    if not has_number:
        display("Password must contain at least one number.", target="output")
        return

    #if all conditions are met
    display("Yay! Your account is successfully created!💎", target="output")

    
    
