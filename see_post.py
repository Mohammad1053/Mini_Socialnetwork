import os

import constants
import utilities


def next_post():
    for root, dirs, files in os.walk(constants.POSTS_BASE_DIR):
        for file in sorted(files, reverse=True):
            yield os.path.join(root, file), file.replace(".txt", "").split("_")


def print_post(post_path, post_date, user_name):
    print("\n")
    print("=" * 50)
    print(f"\n{user_name}\n")
    with open(post_path, 'r') as f:
        print(f.read())
    print(f"\n{utilities.timestamp_to_formatted_datetime(float(post_date))}")
