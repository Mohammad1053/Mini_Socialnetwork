from datetime import datetime

import constants


def print_dict(data_dict, title):
    print("\n")
    print(title)
    for key, value in data_dict.items():
        print(f'({key})- {value}')
    print("\n")


def timestamp_to_formatted_datetime(timestamp):
    return datetime.fromtimestamp(timestamp).strftime(constants.TIME_FORMAT)
