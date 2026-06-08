

def viewProj(usersArray):
    for user in usersArray:
        print(f"{user['firstName']} projects : ")
        for i,proj in enumerate(user["projects"],start=1):
            print(f"""project {i} : 
                            Title : {proj["title"]}
                            details : {proj["details"]}
                            target Money : {proj["targetMoney"]}
                            start Date : {proj["startDate"]}
                            end Date : {proj["endDate"]}""")