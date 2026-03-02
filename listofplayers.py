from pyscript import document, display

#list of names
names = [
            "Balagat, Michael", "Bernardo, Miko", "Caguiron, Carriena", "Calida, Lorenzo", "Chan, Jazmar",
            "Cruz, Rohann", "David, Antonio", "De Guzman, Uno", "De Guzman, Nia","Francisco, Annika",
            "Kaur, Navjot", "Laconsay, Heleina", "Lepasana, Khen", "Lopez, Liam", "Lucman, Mohammad",
            "Malapitan, Caleb","Manahan, Samantha","Manuel, Elyze", "Mendoza, Matthew", "Palafox, Coby",
            "Ramirez, Alfiona", "Reynozo, Izeck", "Santos, Cas", "Santos, Rafaela", "Tolentino, Kelsey",
            "Toribio, Sasha", "Valdez, David"]

def show_names(e):#we put e for event handling
    document.getElementById("output").innerHTML = ""
    display("", target="output")

    #display each name
    for name in names:
        display(name, target="output")