from createProj import validateTitle,validateDetails,validateTargetMoney,validateEndDate,validateStartDate

def editProj(accessUser):
    title = input("enrer title of proj that u want to edit : ").strip()
    for proj in accessUser["projects"]:
        if proj["title"] == title:
            while True:
                match(input("""choose opt :
                        1) title
                        2) details
                        3) targetMoney
                        4) startDate
                        5) endDate
                        6) all
                        7) exit
                        """)):
                    case "1":
                        proj["title"] = validateTitle(input("Enter Proj Title : ").strip()) 
                    case "2":
                        proj["details"] = validateDetails(input("Enter Proj details : ").strip()) 
                    case "3":
                        proj["targetMoney"] = validateTargetMoney(input("Enter Proj target Money : ").strip()) 
                    case "4":
                        proj["startDate"] = validateStartDate(input("Enter Proj start Date (like 25/02/2026) : ").strip()) 
                    case "5":
                        proj["endDate"] = validateEndDate(input("Enter Proj End Date (like 02/03/2026) : ").strip())
                    case "6":
                        proj["title"] = validateTitle(input("Enter Proj Title : ").strip()) 
                        proj["details"] = validateDetails(input("Enter Proj details : ").strip()) 
                        proj["targetMoney"] = validateTargetMoney(input("Enter Proj target Money : ").strip()) 
                        proj["startDate"] = validateStartDate(input("Enter Proj start Date (like 25/02/2026) : ").strip()) 
                        proj["endDate"] = validateEndDate(input("Enter Proj End Date (like 02/03/2026) : ").strip()) 
                    case "7":
                        break
                