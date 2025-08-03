import add_post
import constants
import load_users
import login
import see_post
import utilities


def main():
    user_list = load_users.load_user_list()
    user_name = login.login(user_list)
    if user_name:
        posts = see_post.next_post()
        while True:
            utilities.print_dict(constants.OPTIONS, title="\nSelect what to do: \n")
            option = input()
            if option not in constants.OPTIONS.keys():
                raise Exception("Invalid Choice.")

            if option == "1":
                post_added = add_post.add_new_post(user_name)
                if post_added:
                    continue
            elif option == "2":
                try:
                    post_path, post_data = next(posts)
                    see_post.print_post(post_path, post_data[0], post_data[1])
                except StopIteration:
                    posts = see_post.next_post()


if __name__ == "__main__":
    main()
