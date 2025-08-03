def check_user(all_users, user_name, password):
    """
    Function to check if a username and password match exists.
    :param all_users: List of all members.
    :type all_users: list
    :param user_name: The username that is going to be checked.
    :type user_name: str
    :param password: The password that is going to be checked.
    :type password: str
    :return: True or False
    """
    for user in all_users:
        print(f'user["user_name"]: {user["user_name"]}, user["password"]: {user["password"]}')
        print(f'user_name: {user_name}, user_name: {user_name}')
        if user_name == user["user_name"] and password == user["password"]:
            return True

    return False
