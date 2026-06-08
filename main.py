from auth.signUp import signUp
from auth.logIn import login
from cruds.createProj import createProj
from cruds.viewProj import viewProj
from cruds.editProj import editProj
from cruds.deleteProj import deleteProj

usersArray = []
accessUser = {}


print("---------------------welcome to our fund app---------------------")
while True:
    match(input("Enter login or signup : ").strip()):
        case "login":
            accessUser = login(usersArray)
            break
        case "signup":
            usersArray.append(signUp())
            print("-------Great!! Now try to login ----------")
            accessUser = login(usersArray)
            break 
        case _:
            print("Invalid, Try again ")
            continue

while True :
    match(input("""
        Enter your opt:
            1) create proj fund raise compaign 
            2) view all projects
            3) edit proj
            4) delete proj
            5) search by date
                """).strip()):
        case "1":
            createProj(accessUser)
        case "2":
            viewProj(usersArray)
        case "3":
            editProj(accessUser)
        case "4":
            deleteProj(accessUser)
        case "5":
            pass
        case _:
            print("")
            continue
            
    

print(usersArray,accessUser)
