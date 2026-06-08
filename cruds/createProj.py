import datetime
import re

def createProj(user):
    proj = {}
    proj["title"] = validateTitle(input("Enter Proj Title : ").strip()) 
    proj["details"] = validateDetails(input("Enter Proj details : ").strip()) 
    proj["targetMoney"] = validateTargetMoney(input("Enter Proj target Money : ").strip()) 
    proj["startDate"] = validateStartDate(input("Enter Proj start Date (like 25/02/2026) : ").strip()) 
    proj["endDate"] = validateEndDate(input("Enter Proj End Date (like 02/03/2026) : ").strip()) 
    user["projects"].append(proj)
    


def validateTitle(title):
    if title == "" :
        return validateTitle(input("enter validate title").strip())
    return title

def validateDetails(details):
    if details == "" :
        return validateDetails(input("enter validate details").strip())
    return details

def validateTargetMoney(targetMoney):
    if targetMoney == "" :
        return validateTargetMoney(input("enter validate target Money").strip())
    return targetMoney

def validateStartDate(startDate):
    if startDate == "" or re.fullmatch(r"\d{2}/\d{2}/\d{4}",startDate) or datetime.strptime(startDate, "%d/%m/%Y" < datetime.now()):
        return validateStartDate(input("Enter validate start date").strip())
    return startDate

def validateEndDate(endDate):
    if endDate == "" or re.fullmatch(r"\d{2}/\d{2}/\d{4}",endDate) or datetime.strptime(endDate, "%d/%m/%Y" < datetime.now()):
        return validateEndDate(input("Enter validate end date").strip())
    return endDate



