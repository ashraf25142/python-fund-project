def login(users):
    while True:
        email = input("Enter your Email : ").strip()
        password = input("Enter your password : ").strip()
        for user in users:
            if user["email"] == email and user["password"] == password:
                print("-------------welcome--------------")
                return user
        print("wrong email or password try again")
        continue

