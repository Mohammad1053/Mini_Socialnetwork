import constants


def load_user_list():
    """
    Load user list from csv file.
    :return: user list
    """
    user_list = []
    with open(constants.USER_FILE, "r") as f:
        for line in f:
            user_name, password = line.strip().split(",")
            user_list.append({"user_name": user_name, "password": password})
    return user_list
