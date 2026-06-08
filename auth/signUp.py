import fnmatch
import re
import uuid


def signUp():
    user = {}
    user["firstName"] = validateFirstName(input("Enter First Name : ").strip())
    user["lastName"] = validateLastName(input("Enter Last Name : ").strip())
    user["email"] = validateEmail(input("Enter Your Email : ").strip())
    user["password"] = validPassword(input("Enter Your Password : ").strip())
    confirmPassword = input("Confirm Your Password : ").strip()
    validateConfirmPassword(user["password"], confirmPassword)
    user["phone"] = validatePhoneNumber(input("Enter Your Phone Number : ").strip())
    user["id"] = uuid.uuid4()
    return user


def validateFirstName(firstName):
    if len(firstName) == 0:
        return validateFirstName(input("Wrong, enter First Name: ").strip())
    return firstName


def validateLastName(lastName):
    if len(lastName) == 0:
        return validateLastName(input("Wrong, enter Last Name: ").strip())
    return lastName


def validateEmail(email):
    if fnmatch.fnmatch(email, "*@*.com"):
        return email
    return validateEmail(input("Wrong, enter valid Email: ").strip())


def validPassword(password):
    if len(password) < 8:
        return validPassword(input("Wrong, password should be at least 8 characters, enter valid Password: ").strip())
    return password


def validateConfirmPassword(password, confirmPassword):
    if password != confirmPassword:
        return validateConfirmPassword(password, input("Wrong, passwords do not match. Confirm your Password: ").strip())
    return True


def validatePhoneNumber(phone):
    if re.fullmatch(r"01[0125][0-9]{8}", phone):
        return phone
    return validatePhoneNumber(input("Wrong, enter valid Phone Number: ").strip())

