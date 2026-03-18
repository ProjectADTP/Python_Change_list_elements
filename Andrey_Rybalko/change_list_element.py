def get_changed_list(entered_list):
    changed_list = entered_list.copy()
    changed_list[0], changed_list[-1] = changed_list[-1], changed_list[0]

    return changed_list


def create_list():
    created_list = ["line_1", "line_2", "line_3", "line_4", "line_5"]

    return created_list, get_changed_list(created_list)

print("Исходный список: {}\nИзменённый список: {}".format(*create_list()))

