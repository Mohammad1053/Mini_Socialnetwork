import os
import constants
import time


def add_new_post(username):
    post_body = input("Enter your opinion: \n")
    if len(post_body) <= constants.POST_BODY_LEN:
        current_time = time.time()
        file_name = f"{current_time}_{username}.txt"
        file_path = os.path.join(constants.POSTS_BASE_DIR, file_name)
        with open(file_path, "w") as f:
            f.write(post_body)
        return True

    return False
