import check_user
import constants


def login(user_list):
    login_counter = 0
    while login_counter < constants.INVALID_LOGINS:
        user_name = input("Enter your username: ")
        password = input("Enter your password: ")
        logged_in = check_user.check_user(all_users=user_list, user_name=user_name, password=password)
        if logged_in:
            print("\nDear {u_name}, Welcome to {app_name}!\n".format(u_name=user_name, app_name=constants.APP_NAME))
            return user_name
        else:
            login_counter += 1
            print("\nInvalid username or password!")
            if login_counter == constants.INVALID_LOGINS:
                print("Too many invalid logins, Try again later.\n")
                return False
            else:
                print("Please re-enter your credentials.")
