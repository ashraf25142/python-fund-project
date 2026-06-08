

def deleteProj(accessUser):
    title = input("enrer title of proj that u want to delete : ").strip()
    accessUser["projects"] = [
        proj for proj in accessUser["projects"]
        if proj["title"] != title
    ]