from pyscript import document, display

def show_team(e):
   grade_section = document.getElementById("grade_section").value
  

if grade_section == "":
        display("Please enter your grade and section.")

    elif grade_section == "10 - Emerald":
       display("Red Bulldogs")

    elif grade_section == "10 - Ruby":
        display("Green Hornets")

    elif grade_section == "10 - Sapphire":
        display("Yellow Tigers")

    elif grade_section == "10 - Topaz":
        display("Blue Bears")

    else:
       display("Invalid input. Example: 10 - Emerald")